import pandas as pd
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_folder = os.path.join(project_root, "data")

profiles_file = os.path.join(data_folder, "soc-pokec-profiles.txt")
relationships_file = os.path.join(data_folder, "soc-pokec-relationships.txt")

nodes_csv = os.path.join(data_folder, "nodes.csv")
relationships_csv = os.path.join(data_folder, "relationships.csv")

print("Reading profiles...")

profiles = pd.read_csv(
    profiles_file,
    sep="\t",
    header=None,
    engine="python",
    on_bad_lines="skip"
)


profiles = profiles.fillna("")

profiles.insert(0, "id", range(1, len(profiles) + 1))

profiles.to_csv(nodes_csv, index=False)

print(f"Nodes saved to: {nodes_csv}")

print("Reading relationships...")

relationships = pd.read_csv(
    relationships_file,
    sep="\t",
    header=None,
    names=["from", "to"],
    engine="python"
)

relationships.to_csv(relationships_csv, index=False)

print(f"Relationships saved to: {relationships_csv}")

print("Conversion completed successfully!")