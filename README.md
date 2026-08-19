Graph Database Benchmark

A performance benchmarking project comparing five graph database systems using common graph workloads.

The databases evaluated in this project are:

* Neo4j
* CognoDB
* FalkorDB
* Memgraph
* ArangoDB

The benchmark evaluates database performance using ingestion, graph traversal, lookup, aggregation, and mixed read/write workloads.

⸻

1. Project Overview

This project provides a practical comparison of graph database performance using a common benchmark dataset and consistent workload categories.

The benchmark measures:

* Data ingestion speed
* 1-hop graph traversal
* 2-hop graph traversal
* 3-hop graph traversal
* Point lookup
* Aggregation
* Mixed read/write operations
* P50 latency
* P95 latency
* QPS

The purpose of the project is to understand how different graph database systems perform under equivalent benchmark workloads.

⸻

2. Databases Evaluated

<table>
<tr>
<th>Database</th>
<th>Description</th>
</tr>
<tr>
<td>Neo4j</td>
<td>Graph database designed for storing and querying connected data</td>
</tr>
<tr>
<td>CognoDB</td>
<td>Graph database evaluated as part of this benchmark</td>
</tr>
<tr>
<td>FalkorDB</td>
<td>Graph database optimized for graph workloads</td>
</tr>
<tr>
<td>Memgraph</td>
<td>In-memory graph database</td>
</tr>
<tr>
<td>ArangoDB</td>
<td>Multi-model database supporting graph workloads</td>
</tr>
</table>

⸻

3. Dataset

The benchmark dataset contains:

<table>
<tr>
<th>Dataset Component</th>
<th>Count</th>
</tr>
<tr>
<td>Nodes</td>
<td>10,000</td>
</tr>
<tr>
<td>Relationships</td>
<td>121,716</td>
</tr>
</table>

The dataset is used to evaluate:

* Graph traversal
* Point lookup
* Aggregation
* Data ingestion
* Mixed read/write workloads

Dataset Files

The benchmark data is stored in the data directory.

* benchmark_nodes.csv
* benchmark_relationships.csv

⸻

4. Dataset Preparation

The dataset preparation process follows this workflow:

Original Dataset → Dataset Conversion → Benchmark Dataset → Database Loaders → Graph Databases

The benchmark dataset contains two main files:

* Benchmark Nodes
* Benchmark Relationships

The loader scripts convert the benchmark files into the appropriate storage structure for each database system.

⸻

5. Project Structure

The project is organized into benchmark scripts, loader scripts, data files, results, and documentation.

Benchmark

* benchmark/.env.neo4j
* benchmark/.env.cognodb
* benchmark/.env.falkordb
* benchmark/.env.memgraph
* benchmark/.env.arangodb
* benchmark/run_all.py
* benchmark/test_neo4j.py
* benchmark/test_cognodb.py
* benchmark/test_falkordb.py
* benchmark/test_memgraphdb.py
* benchmark/test_arangodb.py

Loader

* loader/convert_dataset.py
* loader/create_benchmark_dataset.py
* loader/load_neo4j.py
* loader/load_cognodb.py
* loader/load_falkordb.py
* loader/load_memgraphdb.py
* loader/load_arangodb.py

Data

* data/benchmark_nodes.csv
* data/benchmark_relationships.csv

Results

* results/neo4j_results.txt
* results/cognodb_results.txt
* results/falkordb_result.txt
* results/memgraphdb_result.txt
* results/arangodb_result.txt
* results/benchmark_comparison.png

Documentation

* BENCHMARK_REPORT.md
* BENCHMARK_REPORT/report.md
* README.md

Other Files

* requirements.txt
* .gitignore

⸻

6. Benchmark Methodology

The benchmark follows a consistent execution process:

Connect to Database → Verify Connection → Prepare / Load Benchmark Dataset → Select Benchmark Node → Warm-up Operations → Measured Operations → Calculate P50 / P95 / QPS → Save Results → Compare Databases

The same general workload categories are executed against all five database systems.

⸻

7. Metric 1 - Ingest Speed

Ingest speed measures how quickly records can be inserted into the database.

The result is reported as:

records/sec

The basic calculation is:

Ingest Speed = Number of Records / Total Insertion Time

A higher value means the database inserted more records per second.

⸻

8. Metric 2 - 1-Hop Traversal

A 1-hop traversal follows one relationship from a starting node.

Conceptually:

Node A → Node B

The benchmark measures the time required to perform the traversal.

The results are reported using:

* P50
* P95

Lower latency is better.

⸻

9. Metric 3 - 2-Hop Traversal

A 2-hop traversal follows two relationships.

Conceptually:

Node A → Node B → Node C

The benchmark measures the latency required to find nodes two relationships away from the starting node.

Results are reported using:

* P50
* P95

⸻

10. Metric 4 - 3-Hop Traversal

A 3-hop traversal follows three relationships.

Conceptually:

Node A → Node B → Node C → Node D

This workload is useful for measuring how traversal latency behaves as graph traversal depth increases.

Results are reported using:

* P50
* P95

⸻

11. Metric 5 - Point Lookup

Point lookup measures how quickly a specific node can be retrieved.

Conceptually:

Find node where benchmark_id = X

The benchmark measures:

* P50
* P95

Lower latency indicates better lookup performance.

⸻

12. Metric 6 - Aggregation

The aggregation benchmark performs calculations over graph nodes.

The workload includes operations such as:

* COUNT
* AVG
* MIN
* MAX

The benchmark measures:

* P50
* P95

Lower latency indicates better aggregation performance.

⸻

13. Metric 7 - Mixed Read/Write

The mixed workload combines read and write operations.

Conceptually:

READ → WRITE → READ → WRITE → READ → WRITE

The benchmark measures throughput using:

QPS

QPS means Queries/Operations Per Second.

The calculation is:

QPS = Total Operations / Total Execution Time

Higher QPS is better.

⸻

14. P50 Latency

P50 is the median latency.

For example:

P50 = 25 ms

This means approximately half of the measured operations completed within 25 milliseconds.

P50 represents typical performance.

Lower P50 is better.

⸻

15. P95 Latency

P95 represents the 95th percentile latency.

For example:

P95 = 35 ms

This means approximately 95% of the measured operations completed within 35 milliseconds.

P95 is useful for understanding tail latency and slower executions.

Lower P95 is better.

⸻

16. Benchmark Configuration

<table>
<tr>
<th>Configuration</th>
<th>Value</th>
</tr>
<tr>
<td>Warm-up Runs</td>
<td>5</td>
</tr>
<tr>
<td>Measured Runs</td>
<td>30</td>
</tr>
</table>

Warm-up executions are performed before collecting the measured results.

This reduces the influence of initial query and connection overhead.

⸻

17. Final Benchmark Results

17.1 Ingest Speed Results

<table>
<tr>
<th>Database</th>
<th>Ingest Speed</th>
</tr>
<tr>
<td>Neo4j</td>
<td>77,411.54 records/sec</td>
</tr>
<tr>
<td>CognoDB</td>
<td>24,505.84 records/sec</td>
</tr>
<tr>
<td>FalkorDB</td>
<td>393,606.26 records/sec</td>
</tr>
<tr>
<td>Memgraph</td>
<td>47,794.16 records/sec</td>
</tr>
<tr>
<td>ArangoDB</td>
<td>2,812.15 records/sec</td>
</tr>
</table>

FalkorDB achieved the highest measured ingest speed at 393,606.26 records/sec.

Neo4j was the second highest among the collected results.

⸻

17.2 1-Hop Traversal Results

P50

<table>
<tr>
<th>Database</th>
<th>P50</th>
</tr>
<tr>
<td>Neo4j</td>
<td>63.056 ms</td>
</tr>
<tr>
<td>CognoDB</td>
<td>517.308 ms</td>
</tr>
<tr>
<td>FalkorDB</td>
<td>24.407 ms</td>
</tr>
<tr>
<td>Memgraph</td>
<td>148.798 ms</td>
</tr>
<tr>
<td>ArangoDB</td>
<td>302.965 ms</td>
</tr>
</table>

P95

<table>
<tr>
<th>Database</th>
<th>P95</th>
</tr>
<tr>
<td>Neo4j</td>
<td>72.551 ms</td>
</tr>
<tr>
<td>CognoDB</td>
<td>587.322 ms</td>
</tr>
<tr>
<td>FalkorDB</td>
<td>27.845 ms</td>
</tr>
<tr>
<td>Memgraph</td>
<td>169.955 ms</td>
</tr>
<tr>
<td>ArangoDB</td>
<td>346.943 ms</td>
</tr>
</table>

FalkorDB recorded the lowest measured 1-hop traversal latency.

⸻

17.3 2-Hop Traversal Results

P50

<table>
<tr>
<th>Database</th>
<th>P50</th>
</tr>
<tr>
<td>Neo4j</td>
<td>59.886 ms</td>
</tr>
<tr>
<td>CognoDB</td>
<td>505.057 ms</td>
</tr>
<tr>
<td>FalkorDB</td>
<td>25.210 ms</td>
</tr>
<tr>
<td>Memgraph</td>
<td>149.930 ms</td>
</tr>
<tr>
<td>ArangoDB</td>
<td>367.705 ms</td>
</tr>
</table>

P95

<table>
<tr>
<th>Database</th>
<th>P95</th>
</tr>
<tr>
<td>Neo4j</td>
<td>66.763 ms</td>
</tr>
<tr>
<td>CognoDB</td>
<td>588.847 ms</td>
</tr>
<tr>
<td>FalkorDB</td>
<td>29.882 ms</td>
</tr>
<tr>
<td>Memgraph</td>
<td>156.866 ms</td>
</tr>
<tr>
<td>ArangoDB</td>
<td>448.922 ms</td>
</tr>
</table>

FalkorDB recorded the lowest measured 2-hop traversal latency.

⸻

17.4 3-Hop Traversal Results

P50

<table>
<tr>
<th>Database</th>
<th>P50</th>
</tr>
<tr>
<td>Neo4j</td>
<td>61.924 ms</td>
</tr>
<tr>
<td>CognoDB</td>
<td>515.289 ms</td>
</tr>
<tr>
<td>FalkorDB</td>
<td>24.710 ms</td>
</tr>
<tr>
<td>Memgraph</td>
<td>150.446 ms</td>
</tr>
<tr>
<td>ArangoDB</td>
<td>353.045 ms</td>
</tr>
</table>

P95

<table>
<tr>
<th>Database</th>
<th>P95</th>
</tr>
<tr>
<td>Neo4j</td>
<td>77.044 ms</td>
</tr>
<tr>
<td>CognoDB</td>
<td>662.882 ms</td>
</tr>
<tr>
<td>FalkorDB</td>
<td>29.159 ms</td>
</tr>
<tr>
<td>Memgraph</td>
<td>174.274 ms</td>
</tr>
<tr>
<td>ArangoDB</td>
<td>394.561 ms</td>
</tr>
</table>

FalkorDB recorded the lowest measured 3-hop traversal latency.

⸻

17.5 Point Lookup Results

P50

<table>
<tr>
<th>Database</th>
<th>P50</th>
</tr>
<tr>
<td>Neo4j</td>
<td>56.772 ms</td>
</tr>
<tr>
<td>CognoDB</td>
<td>496.108 ms</td>
</tr>
<tr>
<td>FalkorDB</td>
<td>24.059 ms</td>
</tr>
<tr>
<td>Memgraph</td>
<td>148.635 ms</td>
</tr>
<tr>
<td>ArangoDB</td>
<td>265.990 ms</td>
</tr>
</table>

P95

<table>
<tr>
<th>Database</th>
<th>P95</th>
</tr>
<tr>
<td>Neo4j</td>
<td>61.217 ms</td>
</tr>
<tr>
<td>CognoDB</td>
<td>529.687 ms</td>
</tr>
<tr>
<td>FalkorDB</td>
<td>28.115 ms</td>
</tr>
<tr>
<td>Memgraph</td>
<td>180.061 ms</td>
</tr>
<tr>
<td>ArangoDB</td>
<td>269.714 ms</td>
</tr>
</table>

FalkorDB recorded the lowest measured point lookup latency.

⸻

17.6 Aggregation Results

P50

<table>
<tr>
<th>Database</th>
<th>P50</th>
</tr>
<tr>
<td>Neo4j</td>
<td>64.048 ms</td>
</tr>
<tr>
<td>CognoDB</td>
<td>511.374 ms</td>
</tr>
<tr>
<td>FalkorDB</td>
<td>28.135 ms</td>
</tr>
<tr>
<td>Memgraph</td>
<td>156.847 ms</td>
</tr>
<tr>
<td>ArangoDB</td>
<td>264.950 ms</td>
</tr>
</table>

P95

<table>
<tr>
<th>Database</th>
<th>P95</th>
</tr>
<tr>
<td>Neo4j</td>
<td>70.976 ms</td>
</tr>
<tr>
<td>CognoDB</td>
<td>601.045 ms</td>
</tr>
<tr>
<td>FalkorDB</td>
<td>37.606 ms</td>
</tr>
<tr>
<td>Memgraph</td>
<td>183.103 ms</td>
</tr>
<tr>
<td>ArangoDB</td>
<td>310.128 ms</td>
</tr>
</table>

FalkorDB recorded the lowest measured aggregation latency.

⸻

17.7 Mixed Read/Write Results

<table>
<tr>
<th>Database</th>
<th>QPS</th>
</tr>
<tr>
<td>Neo4j</td>
<td>16.10</td>
</tr>
<tr>
<td>CognoDB</td>
<td>2.52</td>
</tr>
<tr>
<td>FalkorDB</td>
<td>42.34</td>
</tr>
<tr>
<td>Memgraph</td>
<td>6.74</td>
</tr>
<tr>
<td>ArangoDB</td>
<td>3.53</td>
</tr>
</table>

FalkorDB achieved the highest measured mixed read/write throughput at 42.34 QPS.

⸻

18. Overall Benchmark Comparison

The collected results show the following observed performance ranking:

<table>
<tr>
<th>Rank</th>
<th>Database</th>
</tr>
<tr>
<td>1</td>
<td>FalkorDB</td>
</tr>
<tr>
<td>2</td>
<td>Neo4j</td>
</tr>
<tr>
<td>3</td>
<td>Memgraph</td>
</tr>
<tr>
<td>4</td>
<td>ArangoDB</td>
</tr>
<tr>
<td>5</td>
<td>CognoDB</td>
</tr>
</table>

This ranking is based specifically on the workloads, dataset, and benchmark environment used in this project.

It should not be interpreted as a universal ranking of the database systems.

⸻

19. Performance Leaders

<table>
<tr>
<th>Metric</th>
<th>Best Database</th>
<th>Result</th>
</tr>
<tr>
<td>Ingest Speed</td>
<td>FalkorDB</td>
<td>393,606.26 records/sec</td>
</tr>
<tr>
<td>1-Hop P50</td>
<td>FalkorDB</td>
<td>24.407 ms</td>
</tr>
<tr>
<td>1-Hop P95</td>
<td>FalkorDB</td>
<td>27.845 ms</td>
</tr>
<tr>
<td>2-Hop P50</td>
<td>FalkorDB</td>
<td>25.210 ms</td>
</tr>
<tr>
<td>2-Hop P95</td>
<td>FalkorDB</td>
<td>29.882 ms</td>
</tr>
<tr>
<td>3-Hop P50</td>
<td>FalkorDB</td>
<td>24.710 ms</td>
</tr>
<tr>
<td>3-Hop P95</td>
<td>FalkorDB</td>
<td>29.159 ms</td>
</tr>
<tr>
<td>Point Lookup P50</td>
<td>FalkorDB</td>
<td>24.059 ms</td>
</tr>
<tr>
<td>Point Lookup P95</td>
<td>FalkorDB</td>
<td>28.115 ms</td>
</tr>
<tr>
<td>Aggregation P50</td>
<td>FalkorDB</td>
<td>28.135 ms</td>
</tr>
<tr>
<td>Aggregation P95</td>
<td>FalkorDB</td>
<td>37.606 ms</td>
</tr>
<tr>
<td>Mixed Read/Write</td>
<td>FalkorDB</td>
<td>42.34 QPS</td>
</tr>
</table>

⸻

20. Performance Interpretation

FalkorDB

FalkorDB produced the strongest measured results in this benchmark.

It achieved:

* Highest ingest throughput
* Lowest 1-hop traversal latency
* Lowest 2-hop traversal latency
* Lowest 3-hop traversal latency
* Lowest point lookup latency
* Lowest aggregation latency
* Highest mixed read/write QPS

Its measured traversal latency remained relatively low as the traversal depth increased from one hop to three hops.

Neo4j

Neo4j produced the second strongest overall observed performance.

Its measured ingest speed was:

77,411.54 records/sec

Its mixed read/write throughput was:

16.10 QPS

Neo4j also produced considerably lower latency than CognoDB, Memgraph, and ArangoDB for most of the tested latency workloads.

Memgraph

Memgraph showed intermediate performance in the collected results.

Its measured values were generally higher than FalkorDB and Neo4j but lower than CognoDB and, for several workloads, ArangoDB.

ArangoDB

ArangoDB recorded comparatively higher latency and lower throughput in this benchmark.

Its measured ingest speed was:

2,812.15 records/sec

Its mixed read/write throughput was:

3.53 QPS

Its traversal workloads also recorded higher latency than FalkorDB, Neo4j, and Memgraph.

CognoDB

CognoDB recorded the highest latency among the collected benchmark results.

For example, its 3-hop traversal produced:

* P50 = 515.289 ms
* P95 = 662.882 ms

Its mixed read/write throughput was:

2.52 QPS

⸻

21. Result Visualization

The project includes benchmark result visualization.

The primary comparison chart is stored in:

results/benchmark_comparison.png

Additional charts can be generated for:

* Ingest speed
* Traversal P50
* Traversal P95
* Point lookup
* Aggregation
* Mixed read/write QPS

The visualization is generated using Python and Matplotlib.

⸻

22. Chart Generation

The chart-generation script can be executed using:

python benchmark/create_chart.py

The resulting chart is stored inside the results directory.

⸻

23. Installation

Clone the Repository

git clone https://github.com/diya-manna/graph-database-benchmark.git

Navigate to the Project

cd graph-database-benchmark

Install Required Python Packages

pip install -r requirements.txt

⸻

24. Database Configuration

Database connection details are stored in environment files.

The project uses:

* benchmark/.env.neo4j
* benchmark/.env.cognodb
* benchmark/.env.falkordb
* benchmark/.env.memgraph
* benchmark/.env.arangodb

Example configuration:

* DATABASE_URI=...
* DATABASE_USERNAME=...
* DATABASE_PASSWORD=...

The exact variable names depend on the database.

⸻

25. Security

Database credentials must never be committed to GitHub.

The following files should remain local:

* benchmark/.env.neo4j
* benchmark/.env.cognodb
* benchmark/.env.falkordb
* benchmark/.env.memgraph
* benchmark/.env.arangodb

The .gitignore file should contain rules such as:

* .env
* .env.*
* benchmark/.env.*

If a password is accidentally pushed to a public repository, the password should be changed immediately.

⸻

26. Running the Benchmarks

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

⸻

27. Running All Benchmarks

If the combined benchmark runner is configured:

python benchmark/run_all.py

This can be used to execute the individual database benchmarks and collect their results.

⸻

28. Result Files

The benchmark results are stored in the results directory.

* results/neo4j_results.txt
* results/cognodb_results.txt
* results/falkordb_result.txt
* results/memgraphdb_result.txt
* results/arangodb_result.txt
* results/benchmark_comparison.png

These files contain the measured output produced by the benchmark scripts.

⸻

29. Reproducibility

To reproduce the benchmark:

1. Install Python and the required packages.
2. Clone the repository.
3. Configure database credentials locally.
4. Prepare the benchmark dataset.
5. Load the dataset into the databases.
6. Verify that each database is accessible.
7. Run each benchmark script.
8. Collect the results.
9. Generate comparison charts.
10. Compare the performance metrics.

⸻

30. Important Benchmark Considerations

Benchmark results can be affected by:

* Cloud network latency
* Database server location
* CPU availability
* Memory availability
* Storage performance
* Database configuration
* Query optimization
* Index configuration
* Dataset structure
* Cache state
* Number of iterations
* Concurrent workloads
* Connection overhead

Therefore, the results should be interpreted as measurements for this particular benchmark environment.

⸻

31. Limitations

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

Database configuration, instance size, memory, CPU, and indexing can affect performance.

Workload Coverage

The benchmark focuses on five major workload categories.

It does not represent every possible production graph workload.

⸻

32. Future Improvements

Future versions of the project could include:

* Larger datasets
* Multiple dataset sizes
* 100K+ node benchmarks
* Million-node benchmarks
* Concurrent client testing
* Higher transaction volumes
* Read-heavy workloads
* Write-heavy workloads
* CPU utilization monitoring
* Memory utilization monitoring
* Network utilization monitoring
* Storage utilization monitoring
* Cold-cache testing
* Warm-cache testing
* Index comparison
* Transaction throughput
* Query complexity comparison
* Parallel workload testing
* Automated benchmark reports
* Automated chart generation
* Docker-based environments
* CI/CD benchmark execution

⸻

33. Possible Applications

Social Network Analysis

Example graph:

User → Friend → Follower → Group

Useful operations include:

* Friends
* Friends of friends
* Network expansion
* Community discovery

Recommendation Systems

Example graph:

User → Product → Category → Purchase → Rating

Graph traversal can be used to identify related products and users.

Fraud Detection

Example graph:

User → Account → Transaction → Device → Location

Multi-hop graph traversal can help identify suspicious relationships.

Knowledge Graphs

Example graph:

Person → Organization → Location → Document → Topic

Graph databases can efficiently represent relationships between entities.

⸻

34. Skills Demonstrated

This project demonstrates practical skills in:

* Python
* Graph databases
* Database benchmarking
* Database connectivity
* Query execution
* Performance measurement
* P50/P95 latency analysis
* Throughput measurement
* QPS measurement
* Graph traversal
* Data ingestion
* CSV processing
* Data transformation
* Environment configuration
* Matplotlib
* Data visualization
* Git
* GitHub
* Technical documentation

⸻

35. Project Learning Outcomes

Graph Database Concepts

* Nodes
* Relationships
* Properties
* Graph traversal
* Multi-hop traversal

Performance Engineering

* Latency
* Throughput
* P50
* P95
* QPS
* Warm-up runs
* Benchmark iterations

Database Engineering

* Database connections
* Dataset loading
* Query execution
* Collection management
* Graph traversal queries
* Aggregation queries

Software Engineering

* Python scripting
* Modular benchmark scripts
* Environment variables
* Error handling
* Result collection
* Git version control
* GitHub repository management

⸻

36. Overall Benchmark Conclusion

The completed benchmark provides a practical comparison of five graph database systems using common graph workloads.

Based on the collected measurements, FalkorDB achieved the strongest observed performance across the benchmark.

FalkorDB Results

<table>
<tr>
<th>Metric</th>
<th>Result</th>
</tr>
<tr>
<td>Ingest Speed</td>
<td>393,606.26 records/sec</td>
</tr>
<tr>
<td>1-Hop P50</td>
<td>24.407 ms</td>
</tr>
<tr>
<td>1-Hop P95</td>
<td>27.845 ms</td>
</tr>
<tr>
<td>2-Hop P50</td>
<td>25.210 ms</td>
</tr>
<tr>
<td>2-Hop P95</td>
<td>29.882 ms</td>
</tr>
<tr>
<td>3-Hop P50</td>
<td>24.710 ms</td>
</tr>
<tr>
<td>3-Hop P95</td>
<td>29.159 ms</td>
</tr>
<tr>
<td>Point Lookup P50</td>
<td>24.059 ms</td>
</tr>
<tr>
<td>Point Lookup P95</td>
<td>28.115 ms</td>
</tr>
<tr>
<td>Aggregation P50</td>
<td>28.135 ms</td>
</tr>
<tr>
<td>Aggregation P95</td>
<td>37.606 ms</td>
</tr>
<tr>
<td>Mixed Read/Write</td>
<td>42.34 QPS</td>
</tr>
</table>

Neo4j Results

<table>
<tr>
<th>Metric</th>
<th>Result</th>
</tr>
<tr>
<td>Ingest Speed</td>
<td>77,411.54 records/sec</td>
</tr>
<tr>
<td>1-Hop P50</td>
<td>63.056 ms</td>
</tr>
<tr>
<td>1-Hop P95</td>
<td>72.551 ms</td>
</tr>
<tr>
<td>2-Hop P50</td>
<td>59.886 ms</td>
</tr>
<tr>
<td>2-Hop P95</td>
<td>66.763 ms</td>
</tr>
<tr>
<td>3-Hop P50</td>
<td>61.924 ms</td>
</tr>
<tr>
<td>3-Hop P95</td>
<td>77.044 ms</td>
</tr>
<tr>
<td>Point Lookup P50</td>
<td>56.772 ms</td>
</tr>
<tr>
<td>Point Lookup P95</td>
<td>61.217 ms</td>
</tr>
<tr>
<td>Aggregation P50</td>
<td>64.048 ms</td>
</tr>
<tr>
<td>Aggregation P95</td>
<td>70.976 ms</td>
</tr>
<tr>
<td>Mixed Read/Write</td>
<td>16.10 QPS</td>
</tr>
</table>

The results demonstrate that graph database performance can vary significantly depending on the workload and database system.

⸻

37. Final Performance Summary

<table>
<tr>
<th>Database</th>
<th>Overall Observed Performance</th>
</tr>
<tr>
<td>FalkorDB</td>
<td>1st</td>
</tr>
<tr>
<td>Neo4j</td>
<td>2nd</td>
</tr>
<tr>
<td>Memgraph</td>
<td>3rd</td>
</tr>
<tr>
<td>ArangoDB</td>
<td>4th</td>
</tr>
<tr>
<td>CognoDB</td>
<td>5th</td>
</tr>
</table>

This ranking is based only on the benchmark environment and collected workloads.

⸻

38. Project Status

The project is completed.

Completed Components

* Dataset preparation
* Dataset conversion
* Benchmark dataset creation
* Neo4j connection
* CognoDB connection
* FalkorDB connection
* Memgraph connection
* ArangoDB connection
* Database loading
* Ingest speed benchmark
* 1-hop traversal benchmark
* 2-hop traversal benchmark
* 3-hop traversal benchmark
* Point lookup benchmark
* Aggregation benchmark
* Mixed read/write benchmark
* P50 latency measurement
* P95 latency measurement
* QPS measurement
* Benchmark result collection
* Result comparison
* Benchmark visualization
* Benchmark report
* README documentation
* GitHub repository

⸻

39. Repository

GitHub Repository:

https://github.com/diya-manna/graph-database-benchmark

⸻

40. Author

Graph Database Benchmark Project

Built using Python and multiple graph database technologies.

⸻

41. Conclusion

This project demonstrates a complete workflow for benchmarking graph database systems.

The workflow includes:

Dataset → Data Preparation → Database Loading → Benchmark Execution → Performance Metrics → Comparison → Charts → Report

The benchmark evaluates:

* Ingest Speed
* 1-Hop Traversal
* 2-Hop Traversal
* 3-Hop Traversal
* Point Lookup
* Aggregation
* Mixed Read/Write

The measured results are analyzed using:

* P50 latency
* P95 latency
* QPS
* Records per second

Based on the collected benchmark results, FalkorDB achieved the strongest observed performance across the tested workloads.

The project provides a practical foundation for comparing graph database performance and can be extended in the future with larger datasets, concurrency testing, resource monitoring, and automated benchmark pipelines.