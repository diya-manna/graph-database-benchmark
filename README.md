# graph-database-benchmark
# Graph Database Benchmark

A Python-based benchmarking project for evaluating and comparing the performance of multiple graph database systems using a common social-network dataset and a consistent set of benchmark operations.

The project provides database-specific loaders, benchmark scripts, result collection, and performance comparison across different graph database platforms.

---

## 1. Project Overview

Graph databases are designed to efficiently store and query highly connected data such as social networks, recommendation systems, fraud detection networks, knowledge graphs, and relationship-based applications.

This project focuses on benchmarking different graph database systems using the same dataset and similar operations.

The objective is to measure and compare database performance based on factors such as:

* Data loading
* Node creation
* Relationship creation
* Query execution
* Traversal operations
* Benchmark execution time
* Overall performance

The benchmark framework is implemented in Python and provides separate scripts for each supported database.

---

## 2. Databases Tested

The following graph database systems are included in this benchmark:

| Database | Type                 |
| -------- | -------------------- |
| Neo4j    | Graph Database       |
| ArangoDB | Multi-model Database |
| Memgraph | Graph Database       |
| FalkorDB | Graph Database       |
| Cognodb  | Graph Database       |

Each database has its own loader and benchmark script.

---

## 3. Dataset

The project uses the **soc-Pokec** social-network dataset.

The dataset represents a large social network containing users and relationships between users.

The original dataset contains two major components:

* User/profile information
* User-to-user relationships

For benchmarking purposes, the dataset is converted into suitable node and relationship files.

### Dataset Files

The large dataset files used locally include:

```text
data/
├── soc-pokec-profiles.txt
├── soc-pokec-relationships.txt
├── nodes.csv
└── relationships.csv
```

Additional smaller benchmark datasets are generated for testing:

```text
data/
├── benchmark_nodes.csv
└── benchmark_relationships.csv
```

### Important

The large dataset files are **not stored in this GitHub repository** because of their size.

They remain available locally for benchmark execution.

The `.gitignore` file prevents the large datasets from accidentally being committed.

---

## 4. Project Architecture

The project is organized into three main components:

```text
Dataset
   │
   ▼
Data Conversion
   │
   ▼
Database Loaders
   │
   ├── Neo4j
   ├── ArangoDB
   ├── Memgraph
   ├── FalkorDB
   └── Cognodb
   │
   ▼
Benchmark Tests
   │
   ▼
Results
   │
   ▼
Performance Comparison
```

---

## 5. Project Structure

```text
graph-database-benchmark/
│
├── benchmark/
│   ├── check_db.py
│   ├── create_chart.py
│   ├── run_all.py
│   ├── test_neo4j.py
│   ├── test_arangodb.py
│   ├── test_memgraphdb.py
│   ├── test_falkordb.py
│   └── test_cogndb.py
│
├── loader/
│   ├── convert_dataset.py
│   ├── create_benchmark_dataset.py
│   ├── neo4j_loader.py
│   ├── load_arangodb.py
│   ├── load_memgraphdb.py
│   ├── load_falkordb.py
│   └── load_cognodb.py
│
├── results/
│   ├── arangodb_result.txt
│   ├── cognodb_results.txt
│   ├── falkordb_result.txt
│   ├── memgraphdb_result.txt
│   ├── neo4j_results.txt
│   └── benchmark_comparison.png
│
├── data/
│   └── Local dataset files
│
├── BENCHMARK_REPORT.md/
│   └── report.md
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

# 6. Loader Scripts

The `loader/` directory contains scripts responsible for preparing and loading data into the different databases.

### `convert_dataset.py`

Converts the original dataset into a format suitable for benchmarking.

It prepares the raw dataset for use by the database loaders.

### `create_benchmark_dataset.py`

Creates the smaller benchmark dataset used for controlled testing.

### `neo4j_loader.py`

Loads nodes and relationships into Neo4j.

### `load_arangodb.py`

Loads the benchmark data into ArangoDB.

### `load_memgraphdb.py`

Loads the benchmark data into Memgraph.

### `load_falkordb.py`

Loads the benchmark data into FalkorDB.

### `load_cognodb.py`

Loads the benchmark data into Cognodb.

---

# 7. Benchmark Scripts

The `benchmark/` directory contains the scripts used to test the different database systems.

### `test_neo4j.py`

Runs benchmark operations against Neo4j.

### `test_arangodb.py`

Runs benchmark operations against ArangoDB.

### `test_memgraphdb.py`

Runs benchmark operations against Memgraph.

### `test_falkordb.py`

Runs benchmark operations against FalkorDB.

### `test_cogndb.py`

Runs benchmark operations against Cognodb.

### `check_db.py`

Used to verify database connectivity and availability before running benchmarks.

### `run_all.py`

Provides a centralized way to execute the benchmark process across the supported databases.

### `create_chart.py`

Processes benchmark results and generates a visual comparison chart.

---

# 8. Database Configuration

Database connection information is maintained separately using environment files.

Example:

```text
benchmark/
├── .env.neo4j
├── .env.arangodb
├── .env.memgraph
├── .env.falkordb
└── .env.cognodb
```

These files contain database-specific connection information.

For security reasons, they are excluded from Git using `.gitignore`.

### Example Configuration

A database configuration can contain values such as:

```text
URI=your_database_uri
USER=your_username
PASSWORD=your_password
```

Actual credentials should never be committed to GitHub.

---

# 9. Installation

## Prerequisites

Before running the project, install:

* Python 3
* Git
* Required graph database services/accounts
* Database-specific Python drivers

---

## Clone the Repository

```bash
git clone https://github.com/diya-manna/graph-database-benchmark.git
```

Move into the project directory:

```bash
cd graph-database-benchmark
```

---

## Install Python Dependencies

Run:

```bash
pip install -r requirements.txt
```

If using a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

Then install the dependencies:

```powershell
pip install -r requirements.txt
```

---

# 10. Dataset Preparation

The large dataset is kept locally and is intentionally excluded from GitHub.

Place the required dataset files inside:

```text
data/
```

For example:

```text
data/
├── soc-pokec-profiles.txt
└── soc-pokec-relationships.txt
```

Then run the dataset conversion script:

```powershell
python loader\convert_dataset.py
```

The resulting files can be used by the database loaders.

---

# 11. Creating the Benchmark Dataset

The project also provides a script for creating a smaller dataset suitable for benchmark testing.

Run:

```powershell
python loader\create_benchmark_dataset.py
```

This generates benchmark data such as:

```text
data/benchmark_nodes.csv
data/benchmark_relationships.csv
```

These files are also excluded from GitHub.

---

# 12. Database Loading

After preparing the dataset, use the appropriate loader for each database.

### Neo4j

```powershell
python loader\neo4j_loader.py
```

### ArangoDB

```powershell
python loader\load_arangodb.py
```

### Memgraph

```powershell
python loader\load_memgraphdb.py
```

### FalkorDB

```powershell
python loader\load_falkordb.py
```

### Cognodb

```powershell
python loader\load_cognodb.py
```

Before running each loader, make sure the corresponding database configuration is correctly configured.

---

# 13. Database Connectivity Testing

Before running the benchmark, database connectivity can be checked using:

```powershell
python benchmark\check_db.py
```

Individual database connections can also be tested using their respective benchmark scripts.

---

# 14. Running Individual Benchmarks

### Neo4j

```powershell
python benchmark\test_neo4j.py
```

### ArangoDB

```powershell
python benchmark\test_arangodb.py
```

### Memgraph

```powershell
python benchmark\test_memgraphdb.py
```

### FalkorDB

```powershell
python benchmark\test_falkordb.py
```

### Cognodb

```powershell
python benchmark\test_cogndb.py
```

---

# 15. Running the Complete Benchmark

The project includes a centralized benchmark runner:

```powershell
python benchmark\run_all.py
```

This allows the benchmark process to be executed in a consistent manner across the supported databases.

---

# 16. Benchmark Results

The benchmark results are stored in the `results/` directory.

Example result files:

```text
results/
├── arangodb_result.txt
├── cognodb_results.txt
├── falkordb_result.txt
├── memgraphdb_result.txt
└── neo4j_results.txt
```

A comparison chart is also generated:

```text
results/benchmark_comparison.png
```

The chart provides a visual comparison of the benchmark performance.

---

# 17. Result Analysis

The benchmark results can be used to compare the databases based on their measured execution times.

A lower execution time generally indicates better performance for the specific benchmark operation being measured.

However, database performance depends on several factors, including:

* Dataset size
* Hardware
* Network latency
* Database configuration
* Indexing
* Query design
* Memory allocation
* Database version
* Deployment environment

Therefore, the benchmark results should be interpreted specifically within the environment in which the tests were performed.

---

# 18. Security

Database credentials and other sensitive configuration information are intentionally excluded from this repository.

The `.gitignore` file contains rules for excluding:

```text
.env
.env.*
*.env
benchmark/.env.*
```

Large datasets are also excluded:

```text
data/
```

This prevents credentials and large files from accidentally being uploaded to GitHub.

---

# 19. Technologies Used

### Programming Language

* Python

### Databases

* Neo4j
* ArangoDB
* Memgraph
* FalkorDB
* Cognodb

### Development Tools

* Git
* GitHub
* Python virtual environments
* Database-specific Python drivers

### Data Processing

* CSV
* Python file processing
* Graph datasets

---

# 20. Key Features

* Supports multiple graph database systems
* Common dataset for database comparison
* Separate database loading scripts
* Separate benchmark scripts
* Automated benchmark execution
* Result collection
* Performance comparison chart
* Environment-based database configuration
* Sensitive credentials excluded from GitHub
* Large datasets excluded from source control

---

# 21. Learning Outcomes

This project provides practical experience with:

* Graph database concepts
* Database connectivity
* Python database drivers
* Data loading and transformation
* Benchmark design
* Query execution
* Performance measurement
* Result analysis
* Git and GitHub
* Environment variable management
* Handling large datasets

---

# 22. Future Improvements

Possible future improvements include:

* Adding more graph databases
* Adding more benchmark queries
* Automating repeated benchmark runs
* Calculating average execution time
* Measuring memory usage
* Measuring CPU usage
* Adding statistical analysis
* Creating an interactive benchmark dashboard
* Supporting Docker-based database deployment
* Adding automated CI/CD benchmark execution

---

# 23. Author

**Diya Manna**

Graph Database Benchmarking Project

---

## License

This project is intended for educational, research, and benchmarking purposes.
