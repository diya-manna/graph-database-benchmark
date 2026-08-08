from arango import ArangoClient
from dotenv import load_dotenv
import os
import csv

# Load .env from project root
env_path = os.path.join(os.path.dirname(__file__), "..", ".env")
load_dotenv(dotenv_path=env_path)

HOST = os.getenv("ARANGODB_HOST")
USERNAME = os.getenv("ARANGODB_USERNAME")
PASSWORD = os.getenv("ARANGODB_PASSWORD")
DATABASE = os.getenv("ARANGODB_DATABASE")

print("HOST:", HOST)
print("USER:", USERNAME)
print("PASSWORD:", "*" * len(PASSWORD) if PASSWORD else None)
print("DATABASE:", DATABASE)

try:
    # Connect ArangoDB
    client = ArangoClient(hosts=HOST)

    db = client.db(
        DATABASE,
        username=USERNAME,
        password=PASSWORD
    )

    # Test connection
    db.version()

    print("\nConnected to ArangoDB Successfully!")

    DATA_PATH = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data"
    )


    def create_document_collection(name):
        if not db.has_collection(name):
            db.create_collection(name)
            print("Created collection:", name)


    def create_edge_collection(name):
        if not db.has_collection(name):
            db.create_collection(name, edge=True)
            print("Created edge collection:", name)


    def load_nodes(file_path):
        create_document_collection("nodes")

        collection = db.collection("nodes")

        with open(file_path, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                collection.insert(row, overwrite=True)

        print("Nodes loaded successfully!")


    def load_edges(file_path):
        create_edge_collection("edges")

        collection = db.collection("edges")

        with open(file_path, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                collection.insert(row, overwrite=True)

        print("Edges loaded successfully!")


    # Dataset files
    nodes_file = os.path.join(DATA_PATH, "nodes.csv")
    edges_file = os.path.join(DATA_PATH, "edges.csv")


    if os.path.exists(nodes_file):
        load_nodes(nodes_file)
    else:
        print("nodes.csv not found in data folder")


    if os.path.exists(edges_file):
        load_edges(edges_file)
    else:
        print("edges.csv not found in data folder")


    print("\nArangoDB Loading Completed!")


except Exception as e:
    print("\nLoading Failed!")
    print(e)