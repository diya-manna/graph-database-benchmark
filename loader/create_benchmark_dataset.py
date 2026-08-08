import csv

LIMIT = 200_000

REL_FILE = "data/relationships.csv"
NODE_FILE = "data/nodes.csv"

OUT_REL = "data/benchmark_relationships.csv"
OUT_NODE = "data/benchmark_nodes.csv"

print("Creating benchmark relationships...")

needed_nodes = set()

with open(REL_FILE, "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)

    columns = reader.fieldnames
    print("Relationship columns:", columns)

    source_col = columns[0]
    target_col = columns[1]

    with open(OUT_REL, "w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=columns)
        writer.writeheader()

        count = 0

        for row in reader:
            writer.writerow(row)

            needed_nodes.add(str(row[source_col]))
            needed_nodes.add(str(row[target_col]))

            count += 1

            if count % 50_000 == 0:
                print("Relationships selected:", count)

            if count >= LIMIT:
                break

print("Total relationships:", count)
print("Nodes required:", len(needed_nodes))

print()
print("Creating benchmark nodes...")

with open(NODE_FILE, "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)

    with open(OUT_NODE, "w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=reader.fieldnames)
        writer.writeheader()

        node_count = 0

        for row in reader:
            if str(row["id"]) in needed_nodes:
                writer.writerow(row)
                node_count += 1

print()
print("==============================")
print("Benchmark dataset created")
print("==============================")
print("Nodes:", node_count)
print("Relationships:", count)
print("Created:")
print(OUT_NODE)
print(OUT_REL)