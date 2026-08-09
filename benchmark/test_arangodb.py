from arango import ArangoClient
from dotenv import load_dotenv
import os
import time


# ============================================================
# LOAD CREDENTIALS
# ============================================================

load_dotenv("benchmark/.env.arangodb")

HOST = os.getenv("ARANGODB_HOST")
USERNAME = os.getenv("ARANGODB_USERNAME")
PASSWORD = os.getenv("ARANGODB_PASSWORD")
DATABASE = os.getenv("ARANGODB_DATABASE")


# ============================================================
# BENCHMARK SETTINGS
# ============================================================

NODE_COLLECTION = "benchmark_nodes"
EDGE_COLLECTION = "benchmark_relationships"

RUNS = 10
WARMUP = 2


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
        + (values[upper] - values[lower])
        * (index - lower)
    )


# ============================================================
# RUN QUERY
# ============================================================

def run_query(db, query, bind_vars=None):

    start = time.perf_counter()

    cursor = db.aql.execute(
        query,
        bind_vars=bind_vars or {}
    )

    list(cursor)

    end = time.perf_counter()

    return (end - start) * 1000


# ============================================================
# BENCHMARK QUERY
# ============================================================

def benchmark_query(
    db,
    query,
    bind_vars=None
):

    # Warm-up
    for _ in range(WARMUP):

        run_query(
            db,
            query,
            bind_vars
        )

    times = []

    for _ in range(RUNS):

        elapsed = run_query(
            db,
            query,
            bind_vars
        )

        times.append(elapsed)

    return (
        percentile(times, 0.50),
        percentile(times, 0.95)
    )


# ============================================================
# 1-HOP TRAVERSAL
# ============================================================

def benchmark_1_hop(db, start_id):

    query = f"""
    WITH {NODE_COLLECTION}

    FOR v, e, p IN 1..1 ANY
        @start_vertex
        {EDGE_COLLECTION}
        LIMIT 100
        RETURN v
    """

    return benchmark_query(
        db,
        query,
        {
            "start_vertex":
                f"{NODE_COLLECTION}/{start_id}"
        }
    )


def benchmark_2_hop(db, start_id):

    query = f"""
    WITH {NODE_COLLECTION}

    FOR v, e, p IN 2..2 ANY
        @start_vertex
        {EDGE_COLLECTION}
        LIMIT 100
        RETURN v
    """

    return benchmark_query(
        db,
        query,
        {
            "start_vertex":
                f"{NODE_COLLECTION}/{start_id}"
        }
    )


def benchmark_3_hop(db, start_id):

    query = f"""
    WITH {NODE_COLLECTION}

    FOR v, e, p IN 3..3 ANY
        @start_vertex
        {EDGE_COLLECTION}
        LIMIT 100
        RETURN v
    """

    return benchmark_query(
        db,
        query,
        {
            "start_vertex":
                f"{NODE_COLLECTION}/{start_id}"
        }
    )

# ============================================================
# POINT LOOKUP
# ============================================================

def benchmark_point_lookup(db, start_id):

    query = f"""
    FOR n IN {NODE_COLLECTION}
        FILTER n._key == @id
        RETURN n
    """

    return benchmark_query(
        db,
        query,
        {
            "id": start_id
        }
    )


# ============================================================
# AGGREGATION
# ============================================================

def benchmark_aggregation(db):

    query = f"""
    FOR n IN {NODE_COLLECTION}
        COLLECT AGGREGATE total = COUNT()
        RETURN total
    """

    return benchmark_query(
        db,
        query
    )


# ============================================================
# MIXED READ / WRITE QPS
# ============================================================

def benchmark_mixed_read_write(db):

    operations = 100

    start = time.perf_counter()

    for i in range(operations):

        # READ
        cursor = db.aql.execute(
            f"""
            FOR n IN {NODE_COLLECTION}
                LIMIT 1
                RETURN n
            """
        )

        list(cursor)

        # WRITE
        db.aql.execute(
            f"""
            INSERT {{
                _key: @key,
                benchmark_temp: true
            }}
            INTO {NODE_COLLECTION}
            OPTIONS {{
                overwriteMode: "ignore"
            }}
            """,
            bind_vars={
                "key": f"temp_{i}"
            }
        )

    elapsed = (
        time.perf_counter() - start
    )

    total_operations = operations * 2

    return total_operations / elapsed


# ============================================================
# INGEST SPEED
# ============================================================

def benchmark_ingest_speed(db):

    collection_name = "benchmark_ingest_test"

    if db.has_collection(collection_name):

        db.delete_collection(
            collection_name
        )

    db.create_collection(
        collection_name
    )

    collection = db.collection(
        collection_name
    )

    documents = []

    for i in range(10000):

        documents.append(
            {
                "_key": f"ingest_{i}",
                "value": i
            }
        )

    start = time.perf_counter()

    collection.insert_many(
        documents,
        overwrite=True
    )

    elapsed = (
        time.perf_counter() - start
    )

    db.delete_collection(
        collection_name
    )

    return len(documents) / elapsed


# ============================================================
# MAIN
# ============================================================

def main():

    print()
    print("==============================================")
    print("             ArangoDB Benchmark")
    print("==============================================")


    try:

        # ----------------------------------------------------
        # CONNECT
        # ----------------------------------------------------

        print()
        print("Connecting to ArangoDB...")

        client = ArangoClient(
            hosts=HOST
        )

        db = client.db(
            DATABASE,
            username=USERNAME,
            password=PASSWORD
        )

        db.version()

        print(
            "Connected Successfully!"
        )


        # ----------------------------------------------------
        # CHECK COLLECTIONS
        # ----------------------------------------------------

        print()
        print(
            "Checking benchmark collections..."
        )

        if not db.has_collection(
            NODE_COLLECTION
        ):

            print(
                f"ERROR: {NODE_COLLECTION} "
                "collection not found."
            )

            return

        if not db.has_collection(
            EDGE_COLLECTION
        ):

            print(
                f"ERROR: {EDGE_COLLECTION} "
                "collection not found."
            )

            return

        print(
            f"{NODE_COLLECTION}: FOUND"
        )

        print(
            f"{EDGE_COLLECTION}: FOUND"
        )


        # ----------------------------------------------------
        # DATASET SIZE
        # ----------------------------------------------------

        node_count = db.collection(
            NODE_COLLECTION
        ).count()

        edge_count = db.collection(
            EDGE_COLLECTION
        ).count()

        print()
        print(
            "Benchmark Nodes:",
            node_count
        )

        print(
            "Benchmark Relationships:",
            edge_count
        )


        # ----------------------------------------------------
        # GET START NODE
        # ----------------------------------------------------

        cursor = db.aql.execute(
            f"""
            FOR n IN {NODE_COLLECTION}
                LIMIT 1
                RETURN n._key
            """
        )

        node_ids = list(cursor)

        if not node_ids:

            print(
                "\nERROR: benchmark_nodes is empty."
            )

            return

        start_id = node_ids[0]

        print()
        print(
            "Benchmark start node:",
            start_id
        )


        # ====================================================
        # METRIC 1 — INGEST SPEED
        # ====================================================

        print()
        print(
            "[1/5] Measuring ingest speed..."
        )

        ingest_speed = (
            benchmark_ingest_speed(db)
        )

        print(
            f"Ingest Speed: "
            f"{ingest_speed:.2f} records/sec"
        )


        # ====================================================
        # METRIC 2 — TRAVERSAL
        # ====================================================

        print()
        print(
            "[2/5] Measuring 1-hop traversal..."
        )

        p50_1, p95_1 = (
            benchmark_1_hop(
                db,
                start_id
            )
        )

        print(
            f"1-Hop Traversal:"
            f"\n  P50: {p50_1:.3f} ms"
            f"\n  P95: {p95_1:.3f} ms"
        )


        print()
        print(
            "Measuring 2-hop traversal..."
        )

        p50_2, p95_2 = (
            benchmark_2_hop(
                db,
                start_id
            )
        )

        print(
            f"2-Hop Traversal:"
            f"\n  P50: {p50_2:.3f} ms"
            f"\n  P95: {p95_2:.3f} ms"
        )


        print()
        print(
            "Measuring 3-hop traversal..."
        )

        p50_3, p95_3 = (
            benchmark_3_hop(
                db,
                start_id
            )
        )

        print(
            f"3-Hop Traversal:"
            f"\n  P50: {p50_3:.3f} ms"
            f"\n  P95: {p95_3:.3f} ms"
        )


        # ====================================================
        # METRIC 3 — POINT LOOKUP
        # ====================================================

        print()
        print(
            "[3/5] Measuring point lookup..."
        )

        point_p50, point_p95 = (
            benchmark_point_lookup(
                db,
                start_id
            )
        )

        print(
            f"Point Lookup:"
            f"\n  P50: {point_p50:.3f} ms"
            f"\n  P95: {point_p95:.3f} ms"
        )


        # ====================================================
        # METRIC 4 — AGGREGATION
        # ====================================================

        print()
        print(
            "[4/5] Measuring aggregation..."
        )

        agg_p50, agg_p95 = (
            benchmark_aggregation(db)
        )

        print(
            f"Aggregation:"
            f"\n  P50: {agg_p50:.3f} ms"
            f"\n  P95: {agg_p95:.3f} ms"
        )


        # ====================================================
        # METRIC 5 — MIXED READ / WRITE
        # ====================================================

        print()
        print(
            "[5/5] Measuring mixed read/write..."
        )

        qps = (
            benchmark_mixed_read_write(db)
        )

        print(
            f"Mixed Read/Write QPS: "
            f"{qps:.2f}"
        )


        # ====================================================
        # FINAL RESULTS
        # ====================================================

        print()
        print(
            "=============================================="
        )

        print(
            "        ARANGODB BENCHMARK RESULTS"
        )

        print(
            "=============================================="
        )

        print(
            f"\nIngest Speed:"
            f"\n  {ingest_speed:.2f} records/sec"
        )

        print(
            f"\n1-Hop Traversal:"
            f"\n  P50 = {p50_1:.3f} ms"
            f"\n  P95 = {p95_1:.3f} ms"
        )

        print(
            f"\n2-Hop Traversal:"
            f"\n  P50 = {p50_2:.3f} ms"
            f"\n  P95 = {p95_2:.3f} ms"
        )

        print(
            f"\n3-Hop Traversal:"
            f"\n  P50 = {p50_3:.3f} ms"
            f"\n  P95 = {p95_3:.3f} ms"
        )

        print(
            f"\nPoint Lookup:"
            f"\n  P50 = {point_p50:.3f} ms"
            f"\n  P95 = {point_p95:.3f} ms"
        )

        print(
            f"\nAggregation:"
            f"\n  P50 = {agg_p50:.3f} ms"
            f"\n  P95 = {agg_p95:.3f} ms"
        )

        print(
            f"\nMixed Read/Write:"
            f"\n  QPS = {qps:.2f}"
        )

        print()
        print(
            "=============================================="
        )

        print(
            "ArangoDB Benchmark Completed"
        )

        print(
            "=============================================="
        )


    except Exception as e:

        print()
        print(
            "## ArangoDB Benchmark Failed!"
        )

        print(e)


# ============================================================
# PROGRAM ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()

