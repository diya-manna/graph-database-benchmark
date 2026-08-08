from neo4j import GraphDatabase
import time

URI = "bolt+ssc://3.25.63.59:7687"
USER = "diyaaisha12@gmail.com"
PASSWORD = "Diya2026"

try:
    driver = GraphDatabase.driver(
        URI,
        auth=(USER, PASSWORD)
    )

    driver.verify_connectivity()

    print("Connected Successfully!")

    def run_query(query):
        start = time.time()

        with driver.session() as session:
            result = session.run(query)
            result.consume()

        end = time.time()

        return end - start

    # Query 1
    query1 = """
    MATCH (n)
    RETURN n
    LIMIT 10
    """

    # Query 2
    query2 = """
    MATCH (n)
    RETURN count(n)
    """

    # Query 3
    query3 = """
    MATCH (a)-[r]->(b)
    RETURN count(r)
    """

    q1_time = run_query(query1)
    q2_time = run_query(query2)
    q3_time = run_query(query3)

    print("\n## Memgraph Benchmark Results\n")

    print("Query 1 Time:", q1_time, "seconds")
    print("Query 2 Time:", q2_time, "seconds")
    print("Query 3 Time:", q3_time, "seconds")

    print("\nBenchmark completed")

    driver.close()

except Exception as e:
    print("\nBenchmark Failed!")
    print(e)