from arango import ArangoClient
from dotenv import load_dotenv
import os
import time

env_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(dotenv_path=env_path)

HOST = os.getenv("ARANGODB_HOST")
USERNAME = os.getenv("ARANGODB_USERNAME")
PASSWORD = os.getenv("ARANGODB_PASSWORD")
DATABASE = os.getenv("ARANGODB_DATABASE")

print("HOST:", HOST)
print("USER:", USERNAME)
print("PASSWORD:", "*" * len(PASSWORD))

try:
    client = ArangoClient(hosts=HOST)

    db = client.db(
        DATABASE,
        username=USERNAME,
        password=PASSWORD
    )

    db.version()

    print("\nConnected Successfully!")

    def run_query(query):
        start = time.time()
        db.aql.execute(query)
        end = time.time()
        return end - start

    q1 = run_query("RETURN 1")
    q2 = run_query("FOR i IN 1..10 RETURN i")
    q3 = run_query("RETURN LENGTH([1,2,3,4,5])")

    print("\n## ArangoDB Benchmark Results\n")

    print("Query 1 Time:", q1, "seconds")
    print("Query 2 Time:", q2, "seconds")
    print("Query 3 Time:", q3, "seconds")

    print("\nBenchmark completed")

except Exception as e:
    print("\nConnection Failed!")
    print(e)