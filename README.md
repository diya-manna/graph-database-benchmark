# Graph Database Benchmark

## Performance Comparison of Neo4j, CognoDB, FalkorDB, Memgraph and ArangoDB

A comprehensive graph database benchmarking project that compares the performance of five graph database systems using a common graph dataset and a consistent set of workloads.

The project evaluates graph database performance across:

- Data ingestion
- 1-hop traversal
- 2-hop traversal
- 3-hop traversal
- Point lookup
- Aggregation
- Mixed read/write workloads

The benchmark uses latency percentiles such as P50 and P95 and throughput measurements such as records/sec and QPS.

---

# 1. Project Overview

Graph databases are designed to store and query highly connected data.

Unlike traditional relational databases, graph databases represent information using:

- Nodes
- Relationships
- Properties

Graph databases are commonly used in applications such as:

- Social networks
- Recommendation systems
- Fraud detection
- Knowledge graphs
- Network analysis
- Supply-chain systems
- Identity and access management
- Dependency analysis

Different graph databases can provide different performance characteristics depending on the workload.

This project was created to perform a practical performance comparison of five graph database systems using a common benchmark methodology.

The databases tested are:

1. Neo4j
2. CognoDB
3. FalkorDB
4. Memgraph
5. ArangoDB

---

# 2. Project Objective

The main objective of this project is to measure and compare the performance of different graph databases using common graph workloads.

The benchmark focuses on five major metrics:

1. Ingest Speed
2. 1/2/3-Hop Traversal
3. Point Lookup
4. Aggregation
5. Mixed Read/Write

The benchmark records latency using:

- P50
- P95

and throughput using:

- Records per second
- Queries/operations per second

---

# 3. Databases Tested

## 3.1 Neo4j

Neo4j is a native graph database that uses the Cypher query language.

It is commonly used for:

- Graph analytics
- Knowledge graphs
- Recommendation systems
- Fraud detection
- Network analysis

Neo4j was tested using a cloud-hosted Neo4j database.

---

## 3.2 CognoDB

CognoDB is included as one of the graph database systems evaluated in this benchmark.

The benchmark measures:

- Ingestion throughput
- Point lookup latency
- Graph traversal latency
- Aggregation latency
- Mixed read/write throughput

---

## 3.3 FalkorDB

FalkorDB is a graph database designed for high-performance graph workloads.

The benchmark evaluates:

- Ingest speed
- Point lookup
- 1-hop traversal
- 2-hop traversal
- 3-hop traversal
- Aggregation
- Mixed read/write workload

---

## 3.4 Memgraph

Memgraph is a graph database designed for real-time graph processing.

The benchmark evaluates the same general workload categories used for the other databases.

---

## 3.5 ArangoDB

ArangoDB is a multi-model database that supports graph workloads.

For this benchmark, ArangoDB is used with:

- Node/document collections
- Edge collections
- AQL graph traversal

The benchmark dataset loaded into ArangoDB contains:

- 10,000 nodes
- 121,716 relationships

---

# 4. Dataset

The project uses a graph dataset containing nodes and relationships.

The original dataset was processed and converted into benchmark-compatible CSV files.

The main benchmark files are:

```text
data/
├── benchmark_nodes.csv
└── benchmark_relationships.csv

The benchmark dataset used for ArangoDB contains:

Nodes:         10,000
Relationships: 121,716

The dataset is used to evaluate graph traversal, lookup, aggregation, ingestion and mixed workloads.

5. Dataset Preparation

The dataset preparation process follows this general workflow:

Original Dataset
       |
       v
Dataset Conversion
       |
       v
Benchmark Dataset
       |
       +----------------+
       |                |
       v                v
Benchmark Nodes   Benchmark Relationships
       |                |
       +--------+-------+
                |
                v
        Database Loaders
                |
                v
       Graph Databases

The loader scripts convert the benchmark files into the appropriate storage structure for each database.

6. Project Structure

The project is organized into benchmark scripts, loader scripts, data files, results and documentation.

graph-db-benchmark/
│
├── benchmark/
│   │
│   ├── .env.neo4j
│   ├── .env.cognodb
│   ├── .env.falkordb
│   ├── .env.memgraph
│   ├── .env.arangodb
│   │
│   ├── run_all.py
│   │
│   ├── test_neo4j.py
│   ├── test_cognodb.py
│   ├── test_falkordb.py
│   ├── test_memgraphdb.py
│   └── test_arangodb.py
│
├── loader/
│   │
│   ├── convert_dataset.py
│   ├── create_benchmark_dataset.py
│   ├── load_neo4j.py
│   ├── load_cognodb.py
│   ├── load_falkordb.py
│   ├── load_memgraphdb.py
│   └── load_arangodb.py
│
├── data/
│   ├── benchmark_nodes.csv
│   └── benchmark_relationships.csv
│
├── results/
│   ├── neo4j_results.txt
│   ├── cognodb_results.txt
│   ├── falkordb_result.txt
│   ├── memgraphdb_result.txt
│   ├── arangodb_result.txt
│   └── benchmark_comparison.png
│
├── BENCHMARK_REPORT.md/
│   └── report.md
│
├── requirements.txt
├── .gitignore
└── README.md
7. Benchmark Methodology

The benchmark follows a consistent execution process.

Connect to Database
        |
        v
Verify Connection
        |
        v
Prepare / Load Benchmark Dataset
        |
        v
Select Benchmark Node
        |
        v
Warm-up Operations
        |
        v
Measured Operations
        |
        v
Calculate P50 / P95 / QPS
        |
        v
Save Results
        |
        v
Compare Databases

The same general workload categories are executed against all five database systems.

8. Metric 1 - Ingest Speed

Ingest speed measures how quickly records can be inserted into the database.

The result is reported as:

records/sec

The basic calculation is:

Ingest Speed = Number of Records / Total Insertion Time

A higher value means the database inserted more records per second.

9. Metric 2 - 1-Hop Traversal

A 1-hop traversal follows one relationship from a starting node.

Conceptually:

Node A
  |
  | relationship
  v
Node B

The benchmark measures the time required to perform the traversal.

The results are reported using:

P50
P95

Lower latency is better.

10. Metric 3 - 2-Hop Traversal

A 2-hop traversal follows two relationships.

Node A
  |
  v
Node B
  |
  v
Node C

The benchmark measures the latency required to find nodes two relationships away from the starting node.

Results are reported using:

P50
P95
11. Metric 4 - 3-Hop Traversal

A 3-hop traversal follows three relationships.

Node A
  |
  v
Node B
  |
  v
Node C
  |
  v
Node D

This workload is useful for measuring how traversal latency behaves as graph traversal depth increases.

Results are reported using:

P50
P95
12. Metric 5 - Point Lookup

Point lookup measures how quickly a specific node can be retrieved.

Conceptually:

Find node where benchmark_id = X

The benchmark measures:

P50
P95

Lower latency indicates better lookup performance.

13. Metric 6 - Aggregation

The aggregation benchmark performs calculations over graph nodes.

The workload includes operations such as:

COUNT
AVG
MIN
MAX

The benchmark measures:

P50
P95

Lower latency indicates better aggregation performance.

14. Metric 7 - Mixed Read/Write

The mixed workload combines read and write operations.

Conceptually:

READ
WRITE
READ
WRITE
READ
WRITE
...

The benchmark measures throughput using:

QPS

QPS means Queries/Operations Per Second.

The calculation is:

QPS = Total Operations / Total Execution Time

Higher QPS is better.

15. P50 Latency

P50 is the median latency.

For example:

P50 = 25 ms

means approximately half of the measured operations completed within 25 milliseconds.

P50 represents typical performance.

Lower P50 is better.

16. P95 Latency

P95 represents the 95th percentile latency.

For example:

P95 = 35 ms

means approximately 95% of the measured operations completed within 35 milliseconds.

P95 is useful for understanding tail latency and slower executions.

Lower P95 is better.

17. Benchmark Configuration

The benchmark scripts use warm-up and measured runs.

Typical configuration:

Warm-up Runs: 5
Measured Runs: 30

Warm-up executions are performed before collecting the measured results.

This reduces the influence of initial query and connection overhead.

18. Final Benchmark Results

The following results were collected from the completed benchmark runs.

19. Ingest Speed Results
Database	Ingest Speed
Neo4j	77,411.54 records/sec
CognoDB	24,505.84 records/sec
FalkorDB	393,606.26 records/sec
Memgraph	47,794.16 records/sec
ArangoDB	2,812.15 records/sec

FalkorDB achieved the highest measured ingest speed.

FalkorDB = 393,606.26 records/sec

Neo4j was the second highest among the collected results.

20. 1-Hop Traversal Results
P50
Database	P50
Neo4j	63.056 ms
CognoDB	517.308 ms
FalkorDB	24.407 ms
Memgraph	148.798 ms
ArangoDB	302.965 ms
P95
Database	P95
Neo4j	72.551 ms
CognoDB	587.322 ms
FalkorDB	27.845 ms
Memgraph	169.955 ms
ArangoDB	346.943 ms

FalkorDB recorded the lowest measured 1-hop traversal latency.

21. 2-Hop Traversal Results
P50
Database	P50
Neo4j	59.886 ms
CognoDB	505.057 ms
FalkorDB	25.210 ms
Memgraph	149.930 ms
ArangoDB	367.705 ms
P95
Database	P95
Neo4j	66.763 ms
CognoDB	588.847 ms
FalkorDB	29.882 ms
Memgraph	156.866 ms
ArangoDB	448.922 ms

FalkorDB again recorded the lowest measured latency.

22. 3-Hop Traversal Results
P50
Database	P50
Neo4j	61.924 ms
CognoDB	515.289 ms
FalkorDB	24.710 ms
Memgraph	150.446 ms
ArangoDB	353.045 ms
P95
Database	P95
Neo4j	77.044 ms
CognoDB	662.882 ms
FalkorDB	29.159 ms
Memgraph	174.274 ms
ArangoDB	394.561 ms

FalkorDB recorded the lowest measured 3-hop traversal latency.

23. Point Lookup Results
P50
Database	P50
Neo4j	56.772 ms
CognoDB	496.108 ms
FalkorDB	24.059 ms
Memgraph	148.635 ms
ArangoDB	265.990 ms
P95
Database	P95
Neo4j	61.217 ms
CognoDB	529.687 ms
FalkorDB	28.115 ms
Memgraph	180.061 ms
ArangoDB	269.714 ms

FalkorDB recorded the lowest measured point lookup latency.

24. Aggregation Results
P50
Database	P50
Neo4j	64.048 ms
CognoDB	511.374 ms
FalkorDB	28.135 ms
Memgraph	156.847 ms
ArangoDB	264.950 ms
P95
Database	P95
Neo4j	70.976 ms
CognoDB	601.045 ms
FalkorDB	37.606 ms
Memgraph	183.103 ms
ArangoDB	310.128 ms

FalkorDB recorded the lowest measured aggregation latency.

25. Mixed Read/Write Results
Database	QPS
Neo4j	16.10
CognoDB	2.52
FalkorDB	42.34
Memgraph	6.74
ArangoDB	3.53

FalkorDB achieved the highest measured mixed read/write throughput.

26. Overall Benchmark Comparison

The collected results show the following observed performance ranking:

1. FalkorDB
2. Neo4j
3. Memgraph
4. ArangoDB
5. CognoDB

This ranking is based specifically on the workloads, dataset and benchmark environment used in this project.

It should not be interpreted as a universal ranking of the database systems.

27. Performance Leaders
Metric	Best Database	Result
Ingest Speed	FalkorDB	393,606.26 records/sec
1-Hop P50	FalkorDB	24.407 ms
1-Hop P95	FalkorDB	27.845 ms
2-Hop P50	FalkorDB	25.210 ms
2-Hop P95	FalkorDB	29.882 ms
3-Hop P50	FalkorDB	24.710 ms
3-Hop P95	FalkorDB	29.159 ms
Point Lookup P50	FalkorDB	24.059 ms
Point Lookup P95	FalkorDB	28.115 ms
Aggregation P50	FalkorDB	28.135 ms
Aggregation P95	FalkorDB	37.606 ms
Mixed Read/Write	FalkorDB	42.34 QPS
28. Performance Interpretation
FalkorDB

FalkorDB produced the strongest measured results in this benchmark.

It achieved:

Highest ingest throughput
Lowest 1-hop traversal latency
Lowest 2-hop traversal latency
Lowest 3-hop traversal latency
Lowest point lookup latency
Lowest aggregation latency
Highest mixed read/write QPS

Its measured traversal latency remained relatively low as the traversal depth increased from one hop to three hops.

Neo4j

Neo4j produced the second strongest overall observed performance.

Its measured ingest speed was:

77,411.54 records/sec

Its mixed read/write throughput was:

16.10 QPS

Neo4j also produced considerably lower latency than CognoDB, Memgraph and ArangoDB for most of the tested latency workloads.

Memgraph

Memgraph showed intermediate performance in the collected results.

Its measured values were generally higher than FalkorDB and Neo4j but lower than CognoDB and, for several workloads, ArangoDB.

ArangoDB

ArangoDB recorded comparatively higher latency and lower throughput in this benchmark.

Its measured ingest speed was:

2,812.15 records/sec

Its mixed read/write throughput was:

3.53 QPS

Its traversal workloads also recorded higher latency than FalkorDB, Neo4j and Memgraph.

CognoDB

CognoDB recorded the highest latency among the collected benchmark results.

For example, its 3-hop traversal produced:

P50 = 515.289 ms
P95 = 662.882 ms

Its mixed read/write throughput was:

2.52 QPS
29. Result Visualization

The project includes benchmark result visualization.

The primary comparison chart is stored in:

results/benchmark_comparison.png

Additional charts can be generated for:

Ingest speed
Traversal P50
Traversal P95
Point lookup
Aggregation
Mixed read/write QPS

The visualization is generated using Python and Matplotlib.

30. Chart Generation

The chart-generation script can be executed using:

python benchmark/create_chart.py

The resulting chart is stored inside the results directory.

31. Installation

Clone the repository:

git clone https://github.com/diya-manna/graph-database-benchmark.git

Navigate to the project:

cd graph-database-benchmark

Install the required Python packages:

pip install -r requirements.txt
32. Database Configuration

Database connection details are stored in environment files.

The project uses:

benchmark/.env.neo4j
benchmark/.env.cognodb
benchmark/.env.falkordb
benchmark/.env.memgraph
benchmark/.env.arangodb

Example configuration:

DATABASE_URI=...
DATABASE_USERNAME=...
DATABASE_PASSWORD=...

The exact variable names depend on the database.

33. Security

Database credentials must never be committed to GitHub.

The following files should remain local:

benchmark/.env.neo4j
benchmark/.env.cognodb
benchmark/.env.falkordb
benchmark/.env.memgraph
benchmark/.env.arangodb

The .gitignore file should contain rules such as:

.env
.env.*
benchmark/.env.*

If a password is accidentally pushed to a public repository, the password should be changed immediately.

34. Running the Benchmarks
Neo4j
python benchmark/test_neo4j.py
CognoDB
python benchmark/test_cognodb.py
FalkorDB
python benchmark/test_falkordb.py
Memgraph
python benchmark/test_memgraphdb.py
ArangoDB
python benchmark/test_arangodb.py
35. Running All Benchmarks

If the combined benchmark runner is configured:

python benchmark/run_all.py

This can be used to execute the individual database benchmarks and collect their results.

36. Result Files

The benchmark results are stored in the results directory.

results/
│
├── neo4j_results.txt
├── cognodb_results.txt
├── falkordb_result.txt
├── memgraphdb_result.txt
├── arangodb_result.txt
└── benchmark_comparison.png

These files contain the measured output produced by the benchmark scripts.

37. Reproducibility

To reproduce the benchmark:

Step 1

Install Python and the required packages.

Step 2

Clone the repository.

Step 3

Configure database credentials locally.

Step 4

Prepare the benchmark dataset.

Step 5

Load the dataset into the databases.

Step 6

Verify that each database is accessible.

Step 7

Run each benchmark script.

Step 8

Collect the results.

Step 9

Generate comparison charts.

Step 10

Compare the performance metrics.

38. Important Benchmark Considerations

Benchmark results can be affected by:

Cloud network latency
Database server location
CPU availability
Memory availability
Storage performance
Database configuration
Query optimization
Index configuration
Dataset structure
Cache state
Number of iterations
Concurrent workloads
Connection overhead

Therefore, the results should be interpreted as measurements for this particular benchmark environment.

39. Limitations
Different Database Architectures

The databases use different internal architectures and query execution engines.

Therefore, identical numerical results should not necessarily be expected.

Cloud Infrastructure

Some databases are cloud-hosted.

Network latency between the benchmark machine and database server can affect execution time.

Query Language Differences

Different database systems use different query languages and query optimizers.

The benchmark attempts to measure equivalent workloads, but the internal query execution is not identical.

Dataset Size

The benchmark uses a controlled benchmark dataset.

Larger production datasets may produce different performance characteristics.

Configuration Differences

Database configuration, instance size, memory, CPU and indexing can affect performance.

Workload Coverage

The benchmark focuses on five major workload categories.

It does not represent every possible production graph workload.

40. Future Improvements

Future versions of the project could include:

Larger datasets
Multiple dataset sizes
100K+ node benchmarks
Million-node benchmarks
Concurrent client testing
Higher transaction volumes
Read-heavy workloads
Write-heavy workloads
CPU utilization monitoring
Memory utilization monitoring
Network utilization monitoring
Storage utilization monitoring
Cold-cache testing
Warm-cache testing
Index comparison
Transaction throughput
Query complexity comparison
Parallel workload testing
Automated benchmark reports
Automated chart generation
Docker-based environments
CI/CD benchmark execution
41. Possible Applications

The benchmark methodology can be applied to several real-world graph workloads.

Social Network Analysis

Example graph:

User
 |
 +---- Friend
 |
 +---- Follower
 |
 +---- Group

Useful operations include:

Friends
Friends of friends
Network expansion
Community discovery
Recommendation Systems

Example:

User
 |
 +---- Product
 |
 +---- Category
 |
 +---- Purchase
 |
 +---- Rating

Graph traversal can be used to identify related products and users.

Fraud Detection

Example:

User
 |
 +---- Account
       |
       +---- Transaction
       |
       +---- Device
       |
       +---- Location

Multi-hop graph traversal can help identify suspicious relationships.

Knowledge Graphs

Example:

Person
 |
 +---- Organization
 |
 +---- Location
 |
 +---- Document
 |
 +---- Topic

Graph databases can efficiently represent relationships between entities.

42. Skills Demonstrated

This project demonstrates practical skills in:

Python
Graph databases
Database benchmarking
Database connectivity
Query execution
Performance measurement
P50/P95 latency analysis
Throughput measurement
QPS measurement
Graph traversal
Data ingestion
CSV processing
Data transformation
Environment configuration
Matplotlib
Data visualization
Git
GitHub
Technical documentation
43. Project Learning Outcomes

Through this project, the following concepts were explored:

Graph Database Concepts
Nodes
Relationships
Properties
Graph traversal
Multi-hop traversal
Performance Engineering
Latency
Throughput
P50
P95
QPS
Warm-up runs
Benchmark iterations
Database Engineering
Database connections
Dataset loading
Query execution
Collection management
Graph traversal queries
Aggregation queries
Software Engineering
Python scripting
Modular benchmark scripts
Environment variables
Error handling
Result collection
Git version control
GitHub repository management
44. Overall Benchmark Conclusion

The completed benchmark provides a practical comparison of five graph database systems using common graph workloads.

Based on the collected measurements, FalkorDB achieved the strongest observed performance across the benchmark.

It recorded:

Ingest Speed:
393,606.26 records/sec

1-Hop Traversal:
P50 = 24.407 ms
P95 = 27.845 ms

2-Hop Traversal:
P50 = 25.210 ms
P95 = 29.882 ms

3-Hop Traversal:
P50 = 24.710 ms
P95 = 29.159 ms

Point Lookup:
P50 = 24.059 ms
P95 = 28.115 ms

Aggregation:
P50 = 28.135 ms
P95 = 37.606 ms

Mixed Read/Write:
42.34 QPS

Neo4j produced the next strongest observed performance:

Ingest Speed:
77,411.54 records/sec

1-Hop Traversal:
P50 = 63.056 ms
P95 = 72.551 ms

2-Hop Traversal:
P50 = 59.886 ms
P95 = 66.763 ms

3-Hop Traversal:
P50 = 61.924 ms
P95 = 77.044 ms

Point Lookup:
P50 = 56.772 ms
P95 = 61.217 ms

Aggregation:
P50 = 64.048 ms
P95 = 70.976 ms

Mixed Read/Write:
16.10 QPS

The results demonstrate that graph database performance can vary significantly depending on the workload and database system.

45. Final Performance Summary
Database     Overall Observed Performance
-----------------------------------------
FalkorDB     1st
Neo4j        2nd
Memgraph     3rd
ArangoDB     4th
CognoDB      5th

This ranking is based only on the benchmark environment and collected workloads.

46. Project Status

The project is completed.

Completed components:

[x] Dataset preparation
[x] Dataset conversion
[x] Benchmark dataset creation
[x] Neo4j connection
[x] CognoDB connection
[x] FalkorDB connection
[x] Memgraph connection
[x] ArangoDB connection

[x] Database loading
[x] Ingest speed benchmark

[x] 1-hop traversal benchmark
[x] 2-hop traversal benchmark
[x] 3-hop traversal benchmark

[x] Point lookup benchmark
[x] Aggregation benchmark
[x] Mixed read/write benchmark

[x] P50 latency measurement
[x] P95 latency measurement
[x] QPS measurement

[x] Benchmark result collection
[x] Result comparison
[x] Benchmark visualization
[x] Benchmark report
[x] README documentation
[x] GitHub repository
47. Repository

GitHub Repository:

https://github.com/diya-manna/graph-database-benchmark

48. Author

Graph Database Benchmark Project

Built using Python and multiple graph database technologies.

49. Conclusion

This project demonstrates a complete workflow for benchmarking graph database systems.

The workflow includes:

Dataset
   |
   v
Data Preparation
   |
   v
Database Loading
   |
   v
Benchmark Execution
   |
   +---- Ingest Speed
   |
   +---- 1-Hop Traversal
   |
   +---- 2-Hop Traversal
   |
   +---- 3-Hop Traversal
   |
   +---- Point Lookup
   |
   +---- Aggregation
   |
   +---- Mixed Read/Write
   |
   v
P50 / P95 / QPS
   |
   v
Performance Comparison
   |
   v
Charts + Report

The benchmark provides a practical foundation for comparing graph database performance and can be extended in the future with larger datasets, concurrency testing, resource monitoring and automated benchmark pipelines.


