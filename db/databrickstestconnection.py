from databricks_connector import execute_query

rows = execute_query("SELECT * FROM sqllab.customer LIMIT 5")
for row in rows:
    print(row)
