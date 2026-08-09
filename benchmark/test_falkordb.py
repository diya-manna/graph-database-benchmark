from falkordb import FalkorDB
import time
import statistics
import os
from dotenv import load_dotenv


# ============================================================
# FalkorDB Benchmark Configuration
# ============================================================

load_dotenv("benchmark/.env.falkordb")

HOST = os.getenv("FALKORDB_HOST")
PORT = int(os.getenv("FALKORDB_PORT", "6379"))
USERNAME = os.getenv("FALKORDB_USER")
PASSWORD = os.getenv("FALKORDB_PASSWORD")

GRAPH_NAME = "benchmark"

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

def execute_query(graph, query, params=None):

    start = time.perf_counter()

    if params:
        result = graph.query(
            query,
            params=params
        )
    else:
        result = graph.query(query)

    list(result.result_set)

    end = time.perf_counter()

    return (end - start) * 1000


# ============================================================
# Latency Benchmark
# ============================================================

def benchmark_latency(graph, query, params=None):

    # Warm-up
    for _ in range(WARMUP_RUNS):

        execute_query(
            graph,
            query,
            params
        )

    times = []

    # Measured runs
    for _ in range(MEASURED_RUNS):

        elapsed = execute_query(
            graph,
            query,
            params
        )

        times.append(elapsed)

    return latency_stats(times)


# ============================================================
# 1. Ingest Speed
# ============================================================

def benchmark_ingest(graph):

    number_of_records = 10000

    start = time.perf_counter()

    graph.query(
        """
        UNWIND range(1, $count) AS id
        CREATE (:BenchmarkIngest {
            benchmark_id: id,
            value: id
        })
        """,
        params={
            "count": number_of_records
        }
    )

    elapsed = time.perf_counter() - start

    return number_of_records / elapsed


# ============================================================
# 2. Point Lookup
# ============================================================

def benchmark_point_lookup(graph):

    query = """
    MATCH (n)
    WHERE n.benchmark_id = $id
    RETURN n
    LIMIT 1
    """

    return benchmark_latency(
        graph,
        query,
        {
            "id": 1
        }
    )


# ============================================================
# 3. 1-Hop Traversal
# ============================================================

def benchmark_one_hop(graph):

    query = """
    MATCH (n)-[*1]-(m)
    WHERE n.benchmark_id = $id
    RETURN count(m)
    """

    return benchmark_latency(
        graph,
        query,
        {
            "id": 1
        }
    )


# ============================================================
# 4. 2-Hop Traversal
# ============================================================

def benchmark_two_hop(graph):

    query = """
    MATCH (n)-[*2]-(m)
    WHERE n.benchmark_id = $id
    RETURN count(m)
    """

    return benchmark_latency(
        graph,
        query,
        {
            "id": 1
        }
    )


# ============================================================
# 5. 3-Hop Traversal
# ============================================================

def benchmark_three_hop(graph):

    query = """
    MATCH (n)-[*3]-(m)
    WHERE n.benchmark_id = $id
    RETURN count(m)
    """

    return benchmark_latency(
        graph,
        query,
        {
            "id": 1
        }
    )


# ============================================================
# 6. Aggregation
# ============================================================

def benchmark_aggregation(graph):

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
        graph,
        query
    )


# ============================================================
# 7. Mixed Read / Write
# ============================================================

def benchmark_mixed_read_write(graph):

    operations = 100

    start = time.perf_counter()

    for i in range(operations):

        # READ
        graph.query(
            """
            MATCH (n)
            WHERE n.benchmark_id = $id
            RETURN n
            LIMIT 1
            """,
            params={
                "id": 1
            }
        )

        # WRITE
        graph.query(
            """
            CREATE (:BenchmarkMixed {
                benchmark_id: $id,
                value: $value
            })
            """,
            params={
                "id": i,
                "value": i
            }
        )

    elapsed = time.perf_counter() - start

    total_operations = operations * 2

    return total_operations / elapsed


# ============================================================
# Main Benchmark
# ============================================================

def main():

    if not HOST or not USERNAME or not PASSWORD:

        print("ERROR: FalkorDB credentials not found.")
        print("Check benchmark/.env.falkordb")

        return

    print("\n========================================")
    print("       FalkorDB Benchmark")
    print("========================================\n")

    print("Connecting to FalkorDB...")

    try:

        db = FalkorDB(
            host=HOST,
            port=PORT,
            username=USERNAME,
            password=PASSWORD
        )

        graph = db.select_graph(GRAPH_NAME)

        # Connection test
        graph.query("RETURN 1")

        print("Connected Successfully!\n")

        # ------------------------------------------------
        # Ingest Speed
        # ------------------------------------------------

        ingest_speed = benchmark_ingest(graph)

        print(
            f"Ingest Speed: "
            f"{ingest_speed:.2f} records/sec"
        )

        # ------------------------------------------------
        # Point Lookup
        # ------------------------------------------------

        point = benchmark_point_lookup(graph)

        print(
            f"Point Lookup: "
            f"P50={point['p50']:.3f} ms "
            f"P95={point['p95']:.3f} ms"
        )

        # ------------------------------------------------
        # 1-Hop
        # ------------------------------------------------

        hop1 = benchmark_one_hop(graph)

        print(
            f"1-Hop Traversal: "
            f"P50={hop1['p50']:.3f} ms "
            f"P95={hop1['p95']:.3f} ms"
        )

        # ------------------------------------------------
        # 2-Hop
        # ------------------------------------------------

        hop2 = benchmark_two_hop(graph)

        print(
            f"2-Hop Traversal: "
            f"P50={hop2['p50']:.3f} ms "
            f"P95={hop2['p95']:.3f} ms"
        )

        # ------------------------------------------------
        # 3-Hop
        # ------------------------------------------------

        hop3 = benchmark_three_hop(graph)

        print(
            f"3-Hop Traversal: "
            f"P50={hop3['p50']:.3f} ms "
            f"P95={hop3['p95']:.3f} ms"
        )

        # ------------------------------------------------
        # Aggregation
        # ------------------------------------------------

        aggregation = benchmark_aggregation(graph)

        print(
            f"Aggregation: "
            f"P50={aggregation['p50']:.3f} ms "
            f"P95={aggregation['p95']:.3f} ms"
        )

        # ------------------------------------------------
        # Mixed Read / Write
        # ------------------------------------------------

        mixed_qps = benchmark_mixed_read_write(graph)

        print(
            f"Mixed Read/Write: "
            f"{mixed_qps:.2f} QPS"
        )

        print("\n========================================")
        print("      FalkorDB Benchmark Complete")
        print("========================================")

    except Exception as e:

        print("\nFalkorDB Benchmark Failed!")
        print(e)


if __name__ == "__main__":
    main()

