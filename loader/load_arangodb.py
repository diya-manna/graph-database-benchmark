from arango import ArangoClient
from dotenv import load_dotenv
import os


load_dotenv("benchmark/.env.arangodb")

HOST = os.getenv("ARANGODB_HOST")
USERNAME = os.getenv("ARANGODB_USERNAME")
PASSWORD = os.getenv("ARANGODB_PASSWORD")
DATABASE = os.getenv("ARANGODB_DATABASE")


try:

    client = ArangoClient(
        hosts=HOST
    )

    db = client.db(
        DATABASE,
        username=USERNAME,
        password=PASSWORD
    )

    db.version()

    print("\nConnected to ArangoDB Successfully!")


    # ========================================================
    # Check original collections
    # ========================================================

    if not db.has_collection("nodes"):

        print("\nERROR: nodes collection not found.")
        print("Load the 10K nodes first.")
        exit()

    if not db.has_collection("edges"):

        print("\nERROR: edges collection not found.")
        print("Load the relationships first.")
        exit()


    # ========================================================
    # Delete old benchmark collections
    # ========================================================

    if db.has_collection("benchmark_nodes"):

        db.delete_collection(
            "benchmark_nodes"
        )

        print(
            "Deleted old benchmark_nodes."
        )


    if db.has_collection("benchmark_relationships"):

        db.delete_collection(
            "benchmark_relationships"
        )

        print(
            "Deleted old benchmark_relationships."
        )


    # ========================================================
    # Create benchmark collections
    # ========================================================

    db.create_collection(
        "benchmark_nodes"
    )

    db.create_collection(
        "benchmark_relationships",
        edge=True
    )

    print(
        "Created benchmark collections."
    )


    benchmark_nodes = db.collection(
        "benchmark_nodes"
    )

    benchmark_relationships = db.collection(
        "benchmark_relationships"
    )


    # ========================================================
    # Copy nodes
    # ========================================================

    print(
        "\nCopying nodes to benchmark_nodes..."
    )

    cursor = db.aql.execute(
        """
        FOR n IN nodes
            LIMIT 10000
            RETURN n
        """
    )

    nodes = list(cursor)

    if nodes:

        benchmark_nodes.insert_many(
            nodes,
            overwrite=True
        )


    print(
        f"Benchmark nodes created: {len(nodes)}"
    )


    # ========================================================
    # Get benchmark node IDs
    # ========================================================

    node_ids = set()

    for node in nodes:

        node_ids.add(
            str(node["_key"])
        )


    # ========================================================
    # Copy relationships
    # ========================================================

    print(
        "\nCopying relationships..."
    )

    edge_cursor = db.aql.execute(
        """
        FOR e IN edges
            RETURN e
        """
    )

    edges = []

    for edge in edge_cursor:

        source = edge["_from"].split("/")[-1]
        target = edge["_to"].split("/")[-1]

        if (
            source in node_ids
            and
            target in node_ids
        ):

            edges.append({
                "_from":
                    f"benchmark_nodes/{source}",

                "_to":
                    f"benchmark_nodes/{target}"
            })


    if edges:

        benchmark_relationships.insert_many(
            edges
        )


    print(
        "Benchmark relationships created:",
        len(edges)
    )


    # ========================================================
    # Final verification
    # ========================================================

    node_count = benchmark_nodes.count()
    edge_count = benchmark_relationships.count()


    print(
        "\n======================================"
    )

    print(
        "Benchmark Dataset Ready"
    )

    print(
        "======================================"
    )

    print(
        "benchmark_nodes:",
        node_count
    )

    print(
        "benchmark_relationships:",
        edge_count
    )

    print(
        "\nYou can now run:"
    )

    print(
        "python benchmark\\test_arangodb.py"
    )


except Exception as e:

    print(
        "\nBenchmark Dataset Creation Failed!"
    )

    print(e)

