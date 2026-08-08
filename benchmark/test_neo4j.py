from neo4j import GraphDatabase
import time


uri = "neo4j+s://1e7f80ab.databases.neo4j.io"
user = "1e7f80ab"
password = "XJsSoD9MtCfsLqET7vWuTrEVrP5WJnbC3fUWMW3n2jQ"


driver = GraphDatabase.driver(
    uri,
    auth=(user, password)
)


queries = [
    "MATCH (n) RETURN count(n)",

    "MATCH (n)-[r]->(m) RETURN count(r)",

    "MATCH (n) RETURN n LIMIT 10"
]


with driver.session() as session:

    print("Neo4j Benchmark Results")
    print("-----------------------")

    for i, query in enumerate(queries, 1):

        start = time.time()

        result = session.run(query)

        data = result.data()

        end = time.time()

        print(
            "Query",
            i,
            "Time:",
            round(end-start, 6),
            "seconds"
        )


driver.close()

print("Benchmark completed")