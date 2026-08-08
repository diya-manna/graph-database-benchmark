1. Project Title:-Performance Benchmarking of Graph Databases

Subtitle:-
A Comparative Analysis of Neo4j, Cognodb, ArangoDB, Memgraph, and FalkorDB

2. Introduction
Graph databases are designed to efficiently store and process highly connected data using nodes, relationships, and properties. Different graph database systems provide different levels of query performance depending on their architecture, configuration, dataset, and workload.

This project performs a comparative performance benchmark of five graph database systems: Neo4j, Cognodb, ArangoDB, Memgraph, and FalkorDB. The same dataset and benchmark queries were used to measure query execution time and compare the performance of each database.

3. Objective
The main objective of this project is to evaluate and compare the query execution performance of different graph database systems under a common benchmark workload.

The specific objectives are:

Connect to five graph database systems.
Load the benchmark dataset into each database.
Execute the same set of queries on each database.
Measure query execution time.
Compare the performance of the databases.
Identify the database with the lowest average execution time.

4. Databases Used
Database	Purpose
Neo4j	Graph database benchmark
Cognodb	Graph database benchmark
ArangoDB	Multi-model/graph database benchmark
Memgraph	In-memory graph database benchmark
FalkorDB	Graph database benchmark

5. Methodology
The benchmark was performed using the same dataset and three queries for each database. Each database was first connected to the Python benchmarking environment. The dataset was then loaded using a dedicated loader script. After successful loading, the benchmark queries were executed and their execution times were recorded.

The benchmark results were stored separately in text files for each database. The average execution time of the three queries was then calculated to compare the overall performance.

Workflow

Write:

Dataset
   ↓
Database Connection
   ↓
Data Loading
   ↓
Query Execution
   ↓
Execution Time Measurement
   ↓
Result Collection
   ↓
Performance Comparison

6. Benchmark Queries
Put the exact three queries you used in your benchmark scripts.
For example, if these are the queries you used:

Query 1:
RETURN 1

Query 2:
MATCH (n)
RETURN n
LIMIT 10

Query 3:
MATCH (n)
RETURN count(n)

Write them exactly as they appear in your Python files.

Don't change the queries at this stage.

7. Results
This is the most important section.

Use this table:

Database	Query 1 (s)	Query 2 (s)	Query 3 (s)	Average (s)
FalkorDB	0.030812	0.024695	0.022843	0.026117
Memgraph	0.176798	0.148017	0.254079	0.192965
ArangoDB	0.262395	0.261436	0.261331	0.261721
Neo4j	0.723860	0.092040	0.074283	0.296728
Cognodb	1.460260	0.557556	0.448067	0.821961

8. Performance Analysis
Based on the benchmark results, FalkorDB achieved the lowest average query execution time of approximately 0.026117 seconds. It also achieved the lowest execution time for all three benchmark queries.

Memgraph ranked second with an average execution time of approximately 0.192965 seconds. ArangoDB followed with an average of approximately 0.261721 seconds.

Neo4j recorded an average execution time of approximately 0.296728 seconds. Its Query 1 execution time was considerably higher than its Query 2 and Query 3 times.

Cognodb recorded the highest average execution time among the five databases at approximately 0.821961 seconds.

9. Ranking
1. FalkorDB   → 0.026117 seconds
2. Memgraph   → 0.192965 seconds
3. ArangoDB   → 0.261721 seconds
4. Neo4j      → 0.296728 seconds
5. Cognodb    → 0.821961 seconds

10. Conclusion
This project compared the query execution performance of Neo4j, Cognodb, ArangoDB, Memgraph, and FalkorDB using a common benchmark workload.

Based on the experimental results, FalkorDB achieved the lowest average query execution time among the five evaluated databases and performed best across all three benchmark queries.

Memgraph achieved the second-best average performance, followed by ArangoDB, Neo4j, and Cognodb.

Therefore, under the specific dataset, queries, environment, and configuration used in this experiment, FalkorDB demonstrated the best measured query execution performance.

11. Limitations
This is important because it makes your project look more professional.
The benchmark was conducted using a limited number of queries and a specific dataset. The results may vary depending on dataset size, query complexity, hardware resources, network latency, database configuration, caching, and number of benchmark repetitions.

Therefore, the results should be interpreted as performance measurements for the experimental environment rather than a universal ranking of graph database systems.

12. Technologies Used:-
Programming Language: Python
Database Connectivity: Python database drivers
Benchmarking: Python time module
Data Format: CSV
Operating System: Windows
Databases:
- Neo4j
- Cognodb
- ArangoDB
- Memgraph
- FalkorDB