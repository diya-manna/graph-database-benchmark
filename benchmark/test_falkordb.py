from falkordb import FalkorDB
import time

HOST = "r-6jissuruar.instance-rpvn6yxxf.hc-7up0crkyn.ap-south-1.aws.f2e0a955bb84.cloud"
PORT = 62253
USERNAME = "falkordb"
PASSWORD = "Diya2026"

print("HOST:", HOST)
print("PORT:", PORT)
print("USERNAME:", USERNAME)
print("PASSWORD:", "*" * len(PASSWORD))

try:
    db = FalkorDB(
        host=HOST,
        port=PORT,
        username=USERNAME,
        password=PASSWORD
    )

    graph = db.select_graph("benchmark")

    # Test connection
    graph.query("RETURN 1")

    print("\nConnected Successfully!")

    def run_query(query):
        start = time.time()

        result = graph.query(query)
        list(result.result_set)

        end = time.time()

        return end - start

    query1 = "RETURN 1"

    query2 = """
    MATCH (n)
    RETURN n
    LIMIT 10
    """

    query3 = """
    MATCH (n)
    RETURN count(n)
    """

    q1 = run_query(query1)
    q2 = run_query(query2)
    q3 = run_query(query3)

    print("\n## FalkorDB Benchmark Results\n")

    print("Query 1 Time:", q1, "seconds")
    print("Query 2 Time:", q2, "seconds")
    print("Query 3 Time:", q3, "seconds")

    print("\nBenchmark completed")

except Exception as e:
    print("\nFalkorDB Benchmark Failed!")
    print(e)