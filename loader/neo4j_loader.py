from neo4j import GraphDatabase
import csv

URI = "neo4j+s://1e7f80ab.databases.neo4j.io"
USERNAME = "1e7f80ab"
PASSWORD = "XJsSoD9MtCfsLqET7vWuTrEVrP5WJnbC3fUWMW3n2jQ"

driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)


def load_nodes():
    with open("data/benchmark_nodes.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        with driver.session() as session:
            for row in reader:
                session.run(
                    """
                    CREATE (n:Node {id:$id})
                    """,
                    id=row["id"]
                )

    print("Nodes loaded")


def load_relationships():
    with open("data/benchmark_relationships.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        with driver.session() as session:
            for row in reader:
                session.run(
                    """
                    MATCH (a:Node {id:$source})
                    MATCH (b:Node {id:$target})
                    CREATE (a)-[:RELATES_TO]->(b)
                    """,
                    source=row[list(row.keys())[0]],
                    target=row[list(row.keys())[1]]
                )

    print("Relationships loaded")


load_nodes()
load_relationships()

driver.close()

print("Import completed")