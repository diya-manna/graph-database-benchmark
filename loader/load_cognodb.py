import csv

RELATIONSHIP_LIMIT  = 10_000

input_relationships = "data/relationships.csv"
input_nodes = "data/nodes.csv"

output_relationships = "data/benchmark_relationships.csv"
output_nodes = "data/benchmark_nodes.csv"


print("Creating benchmark relationships...")

needed_nodes = set()

with open(input_relationships, "r", encoding="utf-8", newline="") as infile, \
     open(output_relationships, "w", encoding="utf-8", newline="") as outfile:

    reader = csv.DictReader(infile)

    fieldnames = reader.fieldnames

    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()

    for count, row in enumerate(reader):

        if count >= RELATIONSHIP_LIMIT:
            break

        writer.writerow(row)

        # First two columns are assumed to be source and target IDs
        source = row[fieldnames[0]]
        target = row[fieldnames[1]]

        needed_nodes.add(source)
        needed_nodes.add(target)

        if (count + 1) % 50_000 == 0:
            print("Relationships selected:", count + 1)


print("Relationships selected:", RELATIONSHIP_LIMIT)
print("Unique nodes required:", len(needed_nodes))


print("\nCreating benchmark nodes...")

with open(input_nodes, "r", encoding="utf-8", newline="") as infile, \
     open(output_nodes, "w", encoding="utf-8", newline="") as outfile:

    reader = csv.DictReader(infile)

    fieldnames = reader.fieldnames

    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()

    node_count = 0

    for row in reader:

        node_id = row["id"]

        if node_id in needed_nodes:
            writer.writerow(row)
            node_count += 1

        if node_count % 50_000 == 0 and node_count > 0:
            print("Nodes selected:", node_count)


print("\n==============================")
print("Benchmark dataset created")
print("==============================")
print("Relationships:", RELATIONSHIP_LIMIT)
print("Nodes:", node_count)
print("Files:")
print(output_nodes)
print(output_relationships)