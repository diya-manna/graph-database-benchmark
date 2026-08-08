from neo4j import GraphDatabase

uri = "neo4j+s://1e7f80ab.databases.neo4j.io"
user = "1e7f80ab"
password = "XJsSoD9MtCfsLqET7vWuTrEVrP5WJnbC3fUWMW3n2jQ"

driver = GraphDatabase.driver(uri, auth=(user, password))

with driver.session() as session:
    result = session.run("MATCH (n) RETURN count(n) AS total")
    print("Total nodes:", result.single()["total"])

driver.close()