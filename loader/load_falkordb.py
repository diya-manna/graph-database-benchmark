from falkordb import FalkorDB
import csv
import os

# =========================
# FalkorDB Connection
# =========================

HOST = "r-6jissuruar.instance-rpvn6yxxf.hc-7up0crkyn.ap-south-1.aws.f2e0a955bb84.cloud"
PORT = 62253
USERNAME = "falkordb"
PASSWORD = "Diya2026"

# =========================
# Dataset
# =========================

DATA_PATH = r"C:\graph-db-benchmark\data"

NODES_FILE = os.path.join(DATA_PATH, "nodes.csv")
EDGES_FILE = os.path.join(DATA_PATH, "edges.csv")

print("HOST:", HOST)
print("PORT:", PORT)
print("USERNAME:", USERNAME)
print("PASSWORD:", "*" * len(PASSWORD))

try:

    # Connect to FalkorDB
    db = FalkorDB(
        host=HOST,
        port=PORT,
        username=USERNAME,
        password=PASSWORD
    )

    # Use benchmark graph
    graph = db.select_graph("benchmark")

    # Test connection
    graph.query("RETURN 1")

    print("\nConnected to FalkorDB Successfully!")

    # =========================
    # Load Nodes
    # =========================

    if os.path.exists(NODES_FILE):

        print("\nLoading nodes...")

        with open(NODES_FILE, "r", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            node_count = 0

            for row in reader:

                node_id = row.get("id")

                if not node_id:
                    continue

                properties = {
                    key: value
                    for key, value in row.items()
                    if key != "id" and value is not None
                }

                query = """
                MERGE (n:Node {id: $id})
                SET n += $properties
                """

                graph.query(
                    query,
                    params={
                        "id": node_id,
                        "properties": properties
                    }
                )

                node_count += 1

        print("Nodes loaded:", node_count)

    else:

        print("\nnodes.csv not found:")
        print(NODES_FILE)

    # =========================
    # Load Edges
    # =========================

    if os.path.exists(EDGES_FILE):

        print("\nLoading edges...")

        with open(EDGES_FILE, "r", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            edge_count = 0

            for row in reader:

                source = row.get("source")
                target = row.get("target")

                if not source or not target:
                    continue

                query = """
                MATCH (a:Node {id: $source})
                MATCH (b:Node {id: $target})
                MERGE (a)-[:RELATED_TO]->(b)
                """

                graph.query(
                    query,
                    params={
                        "source": source,
                        "target": target
                    }
                )

                edge_count += 1

        print("Edges loaded:", edge_count)

    else:

        print("\nedges.csv not found:")
        print(EDGES_FILE)

    print("\nFalkorDB Loading Completed!")

except Exception as e:

    print("\nFalkorDB Loading Failed!")
    print(e)