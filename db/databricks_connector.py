# import os
# import pyodbc
# from dotenv import load_dotenv

# # Load .env file into environment
# load_dotenv()

# def get_connection():
#     print("DATABRICKS_HOST:", os.getenv("DATABRICKS_HOST"))
#     print("DATABRICKS_TOKEN:", os.getenv("DATABRICKS_TOKEN"))

#     conn = pyodbc.connect(
#         "Driver={ODBC Driver 17 for SQL Server};"
#         f"Server=tcp:{os.getenv('DATABRICKS_HOST')};"
#         "Port=443;"  # Databricks typically uses 443
#         f"Database={os.getenv('DATABRICKS_DATABASE')};"
#         "UID=token;"
#         f"PWD={os.getenv('DATABRICKS_TOKEN')};"
#         "Encrypt=yes;"
#         "TrustServerCertificate=no;"
#         "HostNameInCertificate=*.databricks.com;"
#         f"HTTPPath={os.getenv('DATABRICKS_HTTP_PATH')};"
#     )
#     return conn


# def execute_query(query, params=None):
#     conn = get_connection()
#     cursor = conn.cursor()
#     cursor.execute(query, params or [])
#     if query.strip().lower().startswith("select"):
#         return cursor.fetchall()
#     conn.commit()
#     return cursor.rowcount

import os
from dotenv import load_dotenv
from databricks import sql

# Load .env file into environment
load_dotenv()

def get_connection():
    print("Host:", os.getenv("DATABRICKS_HOST"))
    print("HTTP Path:", os.getenv("DATABRICKS_HTTP_PATH"))
    print("Database:", os.getenv("DATABRICKS_DATABASE"))
    print("Token starts with:", os.getenv("DATABRICKS_TOKEN")[:6])


    conn = sql.connect(
        server_hostname=os.getenv("DATABRICKS_HOST"),
        http_path=os.getenv("DATABRICKS_HTTP_PATH"),
        access_token=os.getenv("DATABRICKS_TOKEN")
    )
    return conn


def execute_query(query, params=None):
    """
    Execute a SQL query against Databricks.
    If it's a SELECT, returns rows; otherwise returns affected row count.
    """
    with get_connection() as conn:
        with conn.cursor() as cursor:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)

            if query.strip().lower().startswith("select"):
                return cursor.fetchall()
            else:
                return cursor.rowcount
