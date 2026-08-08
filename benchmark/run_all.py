import os
import time
import random
import statistics
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv("benchmark/.env")

URI = os.getenv("COGNODB_URI")
USER = os.getenv("COGNODB_USER")
PASSWORD = os.getenv("COGNODB_PASSWORD")

if not URI or not USER or not PASSWORD:
    raise Exception("CognoDB credentials are missing from benchmark/.env")

driver = GraphDatabase.driver(
    URI,
    auth=(USER, PASSWORD)
)


def run_query(query, params=None):
    with driver.session() as session:
        result = session.run(query, params or {})
        return list(result)


def percentile(values, p):
    values = sorted(values)
    index = int((p / 100) * (len(values) - 1))
    return values[index]


def benchmark_query(name, query, params=None, iterations=100):
    print("\nRunning:", name)

    # Warm-up
    for _ in range(10):
        run_query(query, params)

    latencies = []

    for _ in range(iterations):
        start = time.perf_counter()

        run_query(query, params)

        end = time.perf_counter()

        latencies.append((end - start) * 1000)

    p50 = percentile(latencies, 50)
    p95 = percentile(latencies, 95)

    print("p50:", round(p50, 3), "ms")
    print("p95:", round(p95, 3), "ms")

    return p50, p95


def get_start_node():
    query = """
    MATCH (n)
    RETURN n
    LIMIT 1
    """

    result = run_query(query)

    if not result:
        raise Exception("No nodes found in CognoDB.")

    node = result[0]["n"]

    return dict(node)


def main():

    print("===================================")
    print("CognoDB Benchmark")
    print("===================================")

    # Check database
    result = run_query("RETURN 1 AS test")

    print("Connection successful.")

    # Get a starting node
    start_node = get_start_node()

    node_properties = dict(start_node)

    if not node_properties:
        raise Exception("Starting node has no properties.")

    # Try to find a useful property
    property_name = list(node_properties.keys())[0]
    property_value = node_properties[property_name]

    print("Using property:", property_name)
    print("Using value:", property_value)

    # 1-hop
    benchmark_query(
        "1-hop traversal",
        """
        MATCH (n)-[*1..1]-(m)
        RETURN count(m)
        """
    )

    # 2-hop
    benchmark_query(
        "2-hop traversal",
        """
        MATCH (n)-[*2..2]-(m)
        RETURN count(m)
        """
    )

    # 3-hop
    benchmark_query(
        "3-hop traversal",
        """
        MATCH (n)-[*3..3]-(m)
        RETURN count(m)
        """
    )

    # Point lookup
    benchmark_query(
        "Point lookup",
        """
        MATCH (n)
        WHERE n[$property] = $value
        RETURN n
        LIMIT 1
        """,
        {
            "property": property_name,
            "value": property_value
        }
    )

    # Indexed / filtered lookup
    benchmark_query(
        "Indexed / filtered lookup",
        """
        MATCH (n)
        WHERE n[$property] = $value
        RETURN n
        LIMIT 10
        """,
        {
            "property": property_name,
            "value": property_value
        }
    )

    # Aggregation
    benchmark_query(
        "Aggregation",
        """
        MATCH (n)
        RETURN count(n)
        """
    )

    print("\n===================================")
    print("Benchmark completed")
    print("===================================")

    driver.close()


if __name__ == "__main__":
    main()