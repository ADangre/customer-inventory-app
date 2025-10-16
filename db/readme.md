Got it 👍 — since you’re on **Databricks Community Edition**, the way you get connection details is a little different from the paid tiers. Community Edition doesn’t provide **SQL Warehouses (formerly SQL Endpoints)**, so you won’t see the “SQL Warehouses” tab or the JDBC/ODBC connection details that exist in enterprise workspaces. Instead, you connect directly to your **cluster**.

Here’s how you can find the info you need:

---

## 🔍 Steps to Get Connection Details in Community Edition

1. **Log in** to your Community Edition workspace.  
   URL usually looks like:  
   ```
   https://community.cloud.databricks.com
   ```

2. In the **left sidebar**, click **Compute**.

3. Select the **cluster** you’ve created (you need a running cluster).

4. Go to the **Configuration** tab of the cluster.

5. Scroll down to **Advanced Options → JDBC/ODBC**.  
   There you’ll find:
   - **Server Hostname** (something like `dbc-xxxxxxxx-xxxx.cloud.databricks.com`)  
   - **Port** (usually `443`)  
   - **HTTP Path** (looks like `/sql/1.0/endpoints/<cluster-id>`)

6. Generate a **Personal Access Token**:  
   - Click your username (top right) → **User Settings** → **Developer** → **Access Tokens** → **Generate New Token**.  
   - Copy this token; it will be your password (`PWD`) in the connection string.

---

## 🧩 Example Connection String for Community Edition

```python
import pyodbc

def get_connection():
    conn = pyodbc.connect(
        "Driver={ODBC Driver 17 for SQL Server};"
        "Server=tcp:dbc-xxxxxxxx-xxxx.cloud.databricks.com;"
        "Port=443;"
        "Database=default;"
        "UID=token;"
        "PWD=<your-personal-access-token>;"
        "Encrypt=yes;"
        "TrustServerCertificate=no;"
        "HostNameInCertificate=*.databricks.com;"
        "HTTPPath=/sql/1.0/endpoints/<cluster-id>;"
    )
    return conn
```

---

## ⚠️ Key Notes for Community Edition
- You **must use your cluster’s HTTP Path**, not a SQL Warehouse (since CE doesn’t have warehouses).  
- Replace `Database=default;` with your schema (e.g., `sqllab`).  
- Always keep your **personal access token** secret.  
- You’ll need the **Databricks ODBC driver** installed locally.  

---

👉 Do you want me to show you a **minimal test script** (outside Streamlit) that just runs `SELECT 1` against your CE cluster, so you can confirm the connector works before wiring it into your N‑layer app?