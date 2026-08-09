import os
import time
import statistics

from dotenv import load_dotenv
from neo4j import GraphDatabase


# ============================================================
# LOAD NEO4J CREDENTIALS
# ============================================================

load_dotenv("benchmark/.env.neo4j")

URI = os.getenv("NEO4J_URI")
USER = os.getenv("NEO4J_USERNAME") or os.getenv("NEO4J_USER")
PASSWORD = os.getenv("NEO4J_PASSWORD")


# ============================================================
# BENCHMARK SETTINGS
# ============================================================

WARMUP = 2
RUNS = 10
TRAVERSAL_LIMIT = 100


# ============================================================
# PERCENTILE
# ============================================================

def percentile(values, p):

    values = sorted(values)

    if not values:
        return 0

    index = (len(values) - 1) * p

    lower = int(index)
    upper = min(
        lower + 1,
        len(values) - 1
    )

    if lower == upper:
        return values[lower]

    return (
        values[lower]
        +
        (values[upper] - values[lower])
        * (index - lower)
    )


# ============================================================
# LATENCY STATISTICS
# ============================================================

def latency_stats(times):

    return {
        "p50": percentile(times, 0.50),
        "p95": percentile(times, 0.95),
        "avg": statistics.mean(times)
    }


# ============================================================
# TIMED QUERY
# ============================================================

def timed_query(session, query, **params):

    start = time.perf_counter()

    result = session.run(
        query,
        **params
    )

    result.consume()

    end = time.perf_counter()

    return (
        (end - start) * 1000
    )


# ============================================================
# LATENCY TEST
# ============================================================

def run_latency_test(
    session,
    query,
    **params
):

    # Warmup
    for _ in range(WARMUP):

        timed_query(
            session,
            query,
            **params
        )

    # Measured runs
    times = []

    for _ in range(RUNS):

        elapsed = timed_query(
            session,
            query,
            **params
        )

        times.append(elapsed)

    return latency_stats(times)


# ============================================================
# PREPARE BENCHMARK DATA
# ============================================================

def prepare_benchmark_data(session):

    print(
        "\nPreparing Neo4j benchmark dataset..."
    )

    # --------------------------------------------------------
    # Remove previous benchmark nodes
    # --------------------------------------------------------

    session.run(
        """
        MATCH (n:BenchmarkNode)
        DETACH DELETE n
        """
    ).consume()

    session.run(
        """
        MATCH (n:IngestNode)
        DETACH DELETE n
        """
    ).consume()

    session.run(
        """
        MATCH (n:MixedNode)
        DETACH DELETE n
        """
    ).consume()

    # --------------------------------------------------------
    # Create 10,000 benchmark nodes
    # --------------------------------------------------------

    session.run(
        """
        UNWIND range(1, 10000) AS i

        CREATE (:BenchmarkNode {
            benchmark_id: i,
            value: i
        })
        """
    ).consume()

    # --------------------------------------------------------
    # Create chain relationships
    #
    # 1 -> 2 -> 3 -> ... -> 10000
    # --------------------------------------------------------

    session.run(
        """
        MATCH (a:BenchmarkNode)
        MATCH (b:BenchmarkNode)

        WHERE b.benchmark_id =
              a.benchmark_id + 1

        CREATE (a)-[:BENCHMARK_REL]->(b)
        """
    ).consume()

    print(
        "Benchmark dataset prepared."
    )


# ============================================================
# METRIC 1 — INGEST SPEED
# ============================================================

def ingest_speed(session):

    count = 10000

    print(
        "\nMeasuring ingest speed..."
    )

    # Remove old ingest test data

    session.run(
        """
        MATCH (n:IngestNode)
        DETACH DELETE n
        """
    ).consume()

    start = time.perf_counter()

    session.run(
        """
        UNWIND range(1, $count) AS i

        CREATE (:IngestNode {
            benchmark_id: i,
            value: i
        })
        """,
        count=count
    ).consume()

    elapsed = (
        time.perf_counter() - start
    )

    # Clean up

    session.run(
        """
        MATCH (n:IngestNode)
        DETACH DELETE n
        """
    ).consume()

    return count / elapsed


# ============================================================
# METRIC 2 — POINT LOOKUP
# ============================================================

def point_lookup(session):

    query = """
    MATCH (n:BenchmarkNode)

    WHERE n.benchmark_id = $id

    RETURN n

    LIMIT 1
    """

    return run_latency_test(
        session,
        query,
        id=1
    )


# ============================================================
# METRIC 3 — 1/2/3 HOP TRAVERSAL
# ============================================================

def hop_traversal(
    session,
    hops
):

    query = f"""
    MATCH (n:BenchmarkNode)

    WHERE n.benchmark_id = $id

    MATCH p =
        (n)-[:BENCHMARK_REL*{hops}]->(m)

    WITH m

    LIMIT {TRAVERSAL_LIMIT}

    RETURN count(m)
    """

    return run_latency_test(
        session,
        query,
        id=1
    )


# ============================================================
# METRIC 4 — AGGREGATION
# ============================================================

def aggregation(session):

    query = """
    MATCH (n:BenchmarkNode)

    RETURN
        count(n) AS total,
        avg(n.value) AS average,
        min(n.value) AS minimum,
        max(n.value) AS maximum
    """

    return run_latency_test(
        session,
        query
    )


# ============================================================
# METRIC 5 — MIXED READ / WRITE QPS
# ============================================================

def mixed_read_write(session):

    operations = 100

    print(
        "\nMeasuring mixed read/write..."
    )

    # Remove previous mixed nodes

    session.run(
        """
        MATCH (n:MixedNode)
        DETACH DELETE n
        """
    ).consume()

    start = time.perf_counter()

    for i in range(operations):

        # ----------------------------------------------------
        # READ
        # ----------------------------------------------------

        if i % 2 == 0:

            session.run(
                """
                MATCH (n:BenchmarkNode)

                WHERE n.benchmark_id = $id

                RETURN n

                LIMIT 1
                """,
                id=1
            ).consume()

        # ----------------------------------------------------
        # WRITE
        # ----------------------------------------------------

        else:

            session.run(
                """
                CREATE (:MixedNode {
                    benchmark_id: $id,
                    value: $value
                })
                """,
                id=i,
                value=i
            ).consume()

    elapsed = (
        time.perf_counter() - start
    )

    # Clean up

    session.run(
        """
        MATCH (n:MixedNode)
        DETACH DELETE n
        """
    ).consume()

    return operations / elapsed


# ============================================================
# MAIN
# ============================================================

def main():

    print()
    print(
        "=============================================="
    )

    print(
        "        Neo4j Graph Database Benchmark"
    )

    print(
        "=============================================="
    )

    # --------------------------------------------------------
    # Check credentials
    # --------------------------------------------------------

    if not URI:

        print(
            "\nERROR: NEO4J_URI not found."
        )

        print(
            "Check benchmark/.env.neo4j"
        )

        return

    if not USER:

        print(
            "\nERROR: NEO4J_USER not found."
        )

        return

    if not PASSWORD:

        print(
            "\nERROR: NEO4J_PASSWORD not found."
        )

        return

    driver = None

    try:

        # ----------------------------------------------------
        # CONNECT
        # ----------------------------------------------------

        print(
            "\nConnecting to Neo4j..."
        )

        driver = GraphDatabase.driver(
            URI,
            auth=(
                USER,
                PASSWORD
            )
        )

        driver.verify_connectivity()

        print(
            "Connected Successfully!"
        )

        with driver.session() as session:

            # =================================================
            # PREPARE DATA
            # =================================================

            prepare_benchmark_data(
                session
            )

            # =================================================
            # METRIC 1
            # =================================================

            print(
                "\n[1/5] Ingest Speed"
            )

            ingest_qps = (
                ingest_speed(
                    session
                )
            )

            # =================================================
            # METRIC 2
            # =================================================

            print(
                "\n[2/5] 1/2/3-Hop Traversal"
            )

            print(
                "Measuring 1-hop..."
            )

            hop1 = hop_traversal(
                session,
                1
            )

            print(
                "Measuring 2-hop..."
            )

            hop2 = hop_traversal(
                session,
                2
            )

            print(
                "Measuring 3-hop..."
            )

            hop3 = hop_traversal(
                session,
                3
            )

            # =================================================
            # METRIC 3
            # =================================================

            print(
                "\n[3/5] Point Lookup"
            )

            point = point_lookup(
                session
            )

            # =================================================
            # METRIC 4
            # =================================================

            print(
                "\n[4/5] Aggregation"
            )

            agg = aggregation(
                session
            )

            # =================================================
            # METRIC 5
            # =================================================

            print(
                "\n[5/5] Mixed Read/Write"
            )

            mixed_qps = (
                mixed_read_write(
                    session
                )
            )

            # =================================================
            # FINAL RESULTS
            # =================================================

            print()
            print(
                "=============================================="
            )

            print(
                "          NEO4J BENCHMARK RESULTS"
            )

            print(
                "=============================================="
            )

            print(
                f"\nIngest Speed:"
                f"\n  {ingest_qps:.2f} records/sec"
            )

            print(
                f"\n1-Hop Traversal:"
                f"\n  P50 = {hop1['p50']:.3f} ms"
                f"\n  P95 = {hop1['p95']:.3f} ms"
            )

            print(
                f"\n2-Hop Traversal:"
                f"\n  P50 = {hop2['p50']:.3f} ms"
                f"\n  P95 = {hop2['p95']:.3f} ms"
            )

            print(
                f"\n3-Hop Traversal:"
                f"\n  P50 = {hop3['p50']:.3f} ms"
                f"\n  P95 = {hop3['p95']:.3f} ms"
            )

            print(
                f"\nPoint Lookup:"
                f"\n  P50 = {point['p50']:.3f} ms"
                f"\n  P95 = {point['p95']:.3f} ms"
            )

            print(
                f"\nAggregation:"
                f"\n  P50 = {agg['p50']:.3f} ms"
                f"\n  P95 = {agg['p95']:.3f} ms"
            )

            print(
                f"\nMixed Read/Write:"
                f"\n  QPS = {mixed_qps:.2f}"
            )

            print()
            print(
                "=============================================="
            )

            print(
                "Neo4j Benchmark Completed"
            )

            print(
                "=============================================="
            )

    except Exception as e:

        print()
        print(
            "## Neo4j Benchmark Failed!"
        )

        print(
            e
        )

    finally:

        if driver:

            driver.close()


# ============================================================
# PROGRAM ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()

