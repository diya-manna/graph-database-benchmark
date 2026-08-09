import matplotlib.pyplot as plt
import os


# ============================================================
# DATABASES
# ============================================================

databases = [
    "Neo4j",
    "CognoDB",
    "FalkorDB",
    "Memgraph",
    "ArangoDB"
]


# ============================================================
# FINAL BENCHMARK RESULTS
# ============================================================

# 1. Ingest Speed - records/sec

ingest_speed = [
    77411.54,
    24505.84,
    393606.26,
    47794.16,
    2812.15
]


# 2. Traversal P50 - milliseconds

hop1_p50 = [
    63.056,
    517.308,
    24.407,
    148.798,
    302.965
]

hop2_p50 = [
    59.886,
    505.057,
    25.210,
    149.930,
    367.705
]

hop3_p50 = [
    61.924,
    515.289,
    24.710,
    150.446,
    353.045
]


# 3. Traversal P95 - milliseconds

hop1_p95 = [
    72.551,
    587.322,
    27.845,
    169.955,
    346.943
]

hop2_p95 = [
    66.763,
    588.847,
    29.882,
    156.866,
    448.922
]

hop3_p95 = [
    77.044,
    662.882,
    29.159,
    174.274,
    394.561
]


# 4. Point Lookup

point_p50 = [
    56.772,
    496.108,
    24.059,
    148.635,
    265.990
]

point_p95 = [
    61.217,
    529.687,
    28.115,
    180.061,
    269.714
]


# 5. Aggregation

aggregation_p50 = [
    64.048,
    511.374,
    28.135,
    156.847,
    264.950
]

aggregation_p95 = [
    70.976,
    601.045,
    37.606,
    183.103,
    310.128
]


# 6. Mixed Read / Write QPS

mixed_qps = [
    16.10,
    2.52,
    42.34,
    6.74,
    3.53
]


# ============================================================
# OUTPUT DIRECTORY
# ============================================================

output_dir = os.path.join(
    os.path.dirname(__file__),
    "..",
    "results"
)

os.makedirs(
    output_dir,
    exist_ok=True
)


# ============================================================
# FUNCTION TO CREATE BAR CHART
# ============================================================

def create_chart(
    values,
    title,
    ylabel,
    filename,
    decimals=2
):

    plt.figure(
        figsize=(10, 6)
    )

    bars = plt.bar(
        databases,
        values
    )

    plt.xlabel(
        "Database"
    )

    plt.ylabel(
        ylabel
    )

    plt.title(
        title
    )

    for bar, value in zip(
        bars,
        values
    ):

        plt.text(
            bar.get_x()
            + bar.get_width() / 2,
            bar.get_height(),
            f"{value:.{decimals}f}",
            ha="center",
            va="bottom"
        )

    plt.tight_layout()

    path = os.path.join(
        output_dir,
        filename
    )

    plt.savefig(
        path,
        dpi=300
    )

    plt.close()

    print(
        "Created:",
        path
    )


# ============================================================
# CHART 1 — INGEST SPEED
# ============================================================

create_chart(
    ingest_speed,
    "Graph Database Ingest Speed Comparison",
    "Records per Second",
    "ingest_speed_comparison.png",
    2
)


# ============================================================
# CHART 2 — TRAVERSAL P50
# ============================================================

plt.figure(
    figsize=(11, 6)
)

x = range(len(databases))
width = 0.25

plt.bar(
    [i - width for i in x],
    hop1_p50,
    width=width,
    label="1-Hop"
)

plt.bar(
    x,
    hop2_p50,
    width=width,
    label="2-Hop"
)

plt.bar(
    [i + width for i in x],
    hop3_p50,
    width=width,
    label="3-Hop"
)

plt.xticks(
    list(x),
    databases
)

plt.xlabel(
    "Database"
)

plt.ylabel(
    "Latency (ms)"
)

plt.title(
    "Traversal Latency Comparison - P50"
)

plt.legend()

plt.tight_layout()

plt.savefig(
    os.path.join(
        output_dir,
        "traversal_p50_comparison.png"
    ),
    dpi=300
)

plt.close()

print(
    "Created: traversal_p50_comparison.png"
)


# ============================================================
# CHART 3 — TRAVERSAL P95
# ============================================================

plt.figure(
    figsize=(11, 6)
)

plt.bar(
    [i - width for i in x],
    hop1_p95,
    width=width,
    label="1-Hop"
)

plt.bar(
    x,
    hop2_p95,
    width=width,
    label="2-Hop"
)

plt.bar(
    [i + width for i in x],
    hop3_p95,
    width=width,
    label="3-Hop"
)

plt.xticks(
    list(x),
    databases
)

plt.xlabel(
    "Database"
)

plt.ylabel(
    "Latency (ms)"
)

plt.title(
    "Traversal Latency Comparison - P95"
)

plt.legend()

plt.tight_layout()

plt.savefig(
    os.path.join(
        output_dir,
        "traversal_p95_comparison.png"
    ),
    dpi=300
)

plt.close()

print(
    "Created: traversal_p95_comparison.png"
)


# ============================================================
# CHART 4 — POINT LOOKUP
# ============================================================

plt.figure(
    figsize=(11, 6)
)

plt.bar(
    [i - width / 2 for i in x],
    point_p50,
    width=width,
    label="P50"
)

plt.bar(
    [i + width / 2 for i in x],
    point_p95,
    width=width,
    label="P95"
)

plt.xticks(
    list(x),
    databases
)

plt.xlabel(
    "Database"
)

plt.ylabel(
    "Latency (ms)"
)

plt.title(
    "Point Lookup Latency Comparison"
)

plt.legend()

plt.tight_layout()

plt.savefig(
    os.path.join(
        output_dir,
        "point_lookup_comparison.png"
    ),
    dpi=300
)

plt.close()

print(
    "Created: point_lookup_comparison.png"
)


# ============================================================
# CHART 5 — AGGREGATION
# ============================================================

plt.figure(
    figsize=(11, 6)
)

plt.bar(
    [i - width / 2 for i in x],
    aggregation_p50,
    width=width,
    label="P50"
)

plt.bar(
    [i + width / 2 for i in x],
    aggregation_p95,
    width=width,
    label="P95"
)

plt.xticks(
    list(x),
    databases
)

plt.xlabel(
    "Database"
)

plt.ylabel(
    "Latency (ms)"
)

plt.title(
    "Aggregation Latency Comparison"
)

plt.legend()

plt.tight_layout()

plt.savefig(
    os.path.join(
        output_dir,
        "aggregation_comparison.png"
    ),
    dpi=300
)

plt.close()

print(
    "Created: aggregation_comparison.png"
)


# ============================================================
# CHART 6 — MIXED READ / WRITE
# ============================================================

create_chart(
    mixed_qps,
    "Mixed Read/Write Performance Comparison",
    "Operations per Second (QPS)",
    "mixed_read_write_comparison.png",
    2
)


# ============================================================
# COMPLETED
# ============================================================

print()
print(
    "=============================================="
)

print(
    "All benchmark charts created successfully."
)

print(
   "=============================================="
)