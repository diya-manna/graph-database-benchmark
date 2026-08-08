from neo4j import GraphDatabase
import os
import csv

# Working Memgraph connection
URI = "bolt+ssc://3.25.63.59:7687"
USER = "diyaaisha12@gmail.com"
PASSWORD = "Diya2026"

print("URI:", URI)
print("USER:", USER)
print("PASSWORD:", "*" * len(PASSWORD))

try:
    driver = GraphDatabase.driver(
        URI,
        auth=(USER, PASSWORD)
    )

    driver.verify_connectivity()

    print("\nConnected to Memgraph Successfully!")

    DATA_PATH = r"C:\graph-db-benchmark\data"

    def load_nodes(file_path):
        count = 0

        with open(file_path, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            with driver.session() as session:
                for row in reader:

                    if "id" not in row:
                        print("ERROR: nodes.csv must contain an 'id' column")
                        return

                    properties = dict(row)
                    node_id = properties.pop("id")

                    session.run(
                        """
                        MERGE (n:Node {id: $id})
                        SET n += $properties
                        """,
                        id=node_id,
                        properties=properties
                    )

                    count += 1

        print("Nodes loaded:", count)


    def load_edges(file_path):
        count = 0

        with open(file_path, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            with driver.session() as session:
                for row in reader:

                    if "source" not in row or "target" not in row:
                        print("ERROR: edges.csv must contain 'source' and 'target' columns")
                        return

                    session.run(
                        """
                        MATCH (a:Node {id: $source})
                        MATCH (b:Node {id: $target})
                        MERGE (a)-[:RELATED_TO]->(b)
                        """,
                        source=row["source"],
                        target=row["target"]
                    )

                    count += 1

        print("Edges loaded:", count)


    nodes_file = os.path.join(DATA_PATH, "nodes.csv")
    edges_file = os.path.join(DATA_PATH, "edges.csv")

    if os.path.exists(nodes_file):
        load_nodes(nodes_file)
    else:
        print("nodes.csv not found:", nodes_file)

    if os.path.exists(edges_file):
        load_edges(edges_file)
    else:
        print("edges.csv not found:", edges_file)

    print("\nMemgraph Loading Completed!")

    driver.close()

except Exception as e:
    print("\nLoading Failed!")
    print(e)