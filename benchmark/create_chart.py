import matplotlib.pyplot as plt

databases = [
    "FalkorDB",
    "Memgraph",
    "ArangoDB",
    "Neo4j",
    "Cognodb"
]

average_times = [
    0.026117,
    0.192965,
    0.261721,
    0.296728,
    0.821961
]

plt.figure(figsize=(10, 6))

plt.bar(databases, average_times)

plt.xlabel("Database")
plt.ylabel("Average Query Execution Time (seconds)")
plt.title("Graph Database Benchmark Comparison")

for i, value in enumerate(average_times):
    plt.text(i, value, f"{value:.6f}", ha="center", va="bottom")

plt.tight_layout()

plt.savefig(
    r"C:\graph-db-benchmark\results\benchmark_comparison.png",
    dpi=300
)

plt.show()