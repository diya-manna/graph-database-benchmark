from neo4j import GraphDatabase
from dotenv import load_dotenv
import os
import time

env_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(dotenv_path=env_path)

URI = os.getenv("COGNODB_URI")
USER = os.getenv("COGNODB_USER")
PASSWORD = os.getenv("COGNODB_PASSWORD")

driver = GraphDatabase.driver(
    URI,
    auth=(USER, PASSWORD)
)

def run_query(query):
    with driver.session() as session:
        start = time.time()
        session.run(query).consume()
        end = time.time()
        return end - start


try:
    print("URI:", URI)
    print("USER:", USER)
    print("PASSWORD:", "*" * len(PASSWORD))

    query1 = "RETURN 1"
    query2 = "MATCH (n) RETURN n LIMIT 10"
    query3 = "MATCH (n) RETURN count(n)"

    q1_time = run_query(query1)
    q2_time = run_query(query2)
    q3_time = run_query(query3)

    print("\n## Cognodb Benchmark Results\n")

    print("Query 1 Time:", q1_time, "seconds")
    print("Query 2 Time:", q2_time, "seconds")
    print("Query 3 Time:", q3_time, "seconds")

    print("\nBenchmark completed")

except Exception as e:
    print("\nConnection Failed!")
    print(e)

finally:
    driver.close()