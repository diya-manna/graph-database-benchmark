from neo4j import GraphDatabase
import time
import statistics
import os
from dotenv import load_dotenv


# ============================================================
# Memgraph Benchmark Configuration
# ============================================================

load_dotenv("benchmark/.env.memgraph")

URI = os.getenv("MEMGRAPH_URI")
USER = os.getenv("MEMGRAPH_USER")
PASSWORD = os.getenv("MEMGRAPH_PASSWORD")

WARMUP_RUNS = 5
MEASURED_RUNS = 30


# ============================================================
# Percentile Calculation
# ============================================================

def percentile(values, p):
    values = sorted(values)

    index = (len(values) - 1) * p

    lower = int(index)
    upper = min(lower + 1, len(values) - 1)

    if lower == upper:
        return values[lower]

    return (
        values[lower]
        + (values[upper] - values[lower])
        * (index - lower)
    )


def latency_stats(times):
    return {
        "p50": percentile(times, 0.50),
        "p95": percentile(times, 0.95),
        "average": statistics.mean(times)
    }


# ============================================================
# Execute Query
# ============================================================

def execute_query(session, query, **params):

    start = time.perf_counter()

    result = session.run(query, **params)
    result.consume()

    end = time.perf_counter()

    return (end - start) * 1000


# ============================================================
# Latency Benchmark
# ============================================================

def benchmark_latency(session, query, **params):

    # Warm-up
    for _ in range(WARMUP_RUNS):
        execute_query(
            session,
            query,
            **params
        )

    times = []

    # Measured runs
    for _ in range(MEASURED_RUNS):

        elapsed = execute_query(
            session,
            query,
            **params
        )

        times.append(elapsed)

    return latency_stats(times)


# ============================================================
# 1. Ingest Speed
# ============================================================

def benchmark_ingest(session):

    number_of_records = 10000

    start = time.perf_counter()

    session.run(
        """
        UNWIND range($start_id, $end_id) AS id
        CREATE (:BenchmarkIngest {
            benchmark_id: id,
            value: id
        })
        """,
        start_id=1,
        end_id=number_of_records
    ).consume()

    elapsed = time.perf_counter() - start

    return number_of_records / elapsed


# ============================================================
# 2. Point Lookup
# ============================================================

def benchmark_point_lookup(session):

    query = """
    MATCH (n)
    WHERE n.benchmark_id = $id
    RETURN n
    LIMIT 1
    """

    return benchmark_latency(
        session,
        query,
        id=1
    )


# ============================================================
# 3. 1-Hop Traversal
# ============================================================

def benchmark_one_hop(session):

    query = """
    MATCH (n)-[*1]-(m)
    WHERE n.benchmark_id = $id
    RETURN count(m)
    """

    return benchmark_latency(
        session,
        query,
        id=1
    )


# ============================================================
# 4. 2-Hop Traversal
# ============================================================

def benchmark_two_hop(session):

    query = """
    MATCH (n)-[*2]-(m)
    WHERE n.benchmark_id = $id
    RETURN count(m)
    """

    return benchmark_latency(
        session,
        query,
        id=1
    )


# ============================================================
# 5. 3-Hop Traversal
# ============================================================

def benchmark_three_hop(session):

    query = """
    MATCH (n)-[*3]-(m)
    WHERE n.benchmark_id = $id
    RETURN count(m)
    """

    return benchmark_latency(
        session,
        query,
        id=1
    )


# ============================================================
# 6. Aggregation
# ============================================================

def benchmark_aggregation(session):

    query = """
    MATCH (n)
    WHERE n.benchmark_id IS NOT NULL
    RETURN
        count(n),
        avg(n.value),
        min(n.value),
        max(n.value)
    """

    return benchmark_latency(
        session,
        query
    )


# ============================================================
# 7. Mixed Read / Write
# ============================================================

def benchmark_mixed_read_write(session):

    operations = 100

    start = time.perf_counter()

    for i in range(operations):

        # READ
        session.run(
            """
            MATCH (n)
            WHERE n.benchmark_id = $id
            RETURN n
            LIMIT 1
            """,
            id=1
        ).consume()

        # WRITE
        session.run(
            """
            CREATE (:BenchmarkMixed {
                benchmark_id: $id,
                value: $value
            })
            """,
            id=i,
            value=i
        ).consume()

    elapsed = time.perf_counter() - start

    total_operations = operations * 2

    return total_operations / elapsed


# ============================================================
# Main
# ============================================================

def main():

    if not URI or not USER or not PASSWORD:

        print("ERROR: Memgraph credentials not found.")
        print("Check benchmark/.env.memgraph")

        return

    print("\n========================================")
    print("       Memgraph Benchmark")
    print("========================================\n")

    try:

        driver = GraphDatabase.driver(
            URI,
            auth=(USER, PASSWORD)
        )

        driver.verify_connectivity()

        print("Connected Successfully!\n")

        with driver.session() as session:

            # ------------------------------------------------
            # Ingest Speed
            # ------------------------------------------------

            ingest_speed = benchmark_ingest(session)

            print(
                f"Ingest Speed: "
                f"{ingest_speed:.2f} records/sec"
            )

            # ------------------------------------------------
            # Point Lookup
            # ------------------------------------------------

            point = benchmark_point_lookup(session)

            print(
                f"Point Lookup: "
                f"P50={point['p50']:.3f} ms "
                f"P95={point['p95']:.3f} ms"
            )

            # ------------------------------------------------
            # 1-Hop
            # ------------------------------------------------

            hop1 = benchmark_one_hop(session)

            print(
                f"1-Hop Traversal: "
                f"P50={hop1['p50']:.3f} ms "
                f"P95={hop1['p95']:.3f} ms"
            )

            # ------------------------------------------------
            # 2-Hop
            # ------------------------------------------------

            hop2 = benchmark_two_hop(session)

            print(
                f"2-Hop Traversal: "
                f"P50={hop2['p50']:.3f} ms "
                f"P95={hop2['p95']:.3f} ms"
            )

            # ------------------------------------------------
            # 3-Hop
            # ------------------------------------------------

            hop3 = benchmark_three_hop(session)

            print(
                f"3-Hop Traversal: "
                f"P50={hop3['p50']:.3f} ms "
                f"P95={hop3['p95']:.3f} ms"
            )

            # ------------------------------------------------
            # Aggregation
            # ------------------------------------------------

            aggregation = benchmark_aggregation(session)

            print(
                f"Aggregation: "
                f"P50={aggregation['p50']:.3f} ms "
                f"P95={aggregation['p95']:.3f} ms"
            )

            # ------------------------------------------------
            # Mixed Read / Write
            # ------------------------------------------------

            mixed_qps = benchmark_mixed_read_write(session)

            print(
                f"Mixed Read/Write: "
                f"{mixed_qps:.2f} QPS"
            )

        driver.close()

        print("\n========================================")
        print("      Memgraph Benchmark Complete")
        print("========================================")

    except Exception as e:

        print("\nBenchmark Failed!")
        print(e)


if __name__ == "__main__":
    main()
