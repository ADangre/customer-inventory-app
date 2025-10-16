`README.md` includes **direct instructions for setting up Databricks Community Edition**, creating the schema and tables, and seeding them with some sample data. This will make your project fully reproducible for anyone who clones it.

---

# 📘 Customer Inventory Management App

A full‑stack **data + API + UI project** built on **Databricks Community Edition** with a layered Python architecture and a modern **Streamlit** presentation layer.  
The project demonstrates how to design, build, and visualize CRUD operations across multiple entities (`Customer`, `Address`, `Country`, `Payment`) with geospatial enrichment.

---

## 🚀 Project Setup

### 1. Databricks Community Edition

- Sign up for a free account at [Databricks Community Edition](https://community.cloud.databricks.com/).  
- Once logged in:
  1. Go to **Compute** → create a small cluster (default settings are fine).
  2. Open the **SQL Editor**.
  3. Run the following SQL commands to set up the schema and tables.

---

### 2. Create Schema and Tables

```sql
-- Create schema
CREATE SCHEMA IF NOT EXISTS sqllab;

-- Customer table
CREATE TABLE IF NOT EXISTS sqllab.customer (
    CustID INT,
    CustName STRING,
    Age INT,
    City STRING,
    Salary DECIMAL(10,0),
    address_id BIGINT,
    country_id BIGINT
);

-- Address table
CREATE TABLE IF NOT EXISTS sqllab.address (
    address_id BIGINT,
    street STRING,
    city STRING,
    state STRING,
    zip STRING,
    country_id BIGINT
);

-- Country table
CREATE TABLE IF NOT EXISTS sqllab.country (
    country_id BIGINT,
    country_name STRING
);

-- Payment table
CREATE TABLE IF NOT EXISTS sqllab.payment (
    payment_id BIGINT,
    customer_id BIGINT,
    amount DECIMAL(10,2),
    mode STRING,
    payment_date DATE,
    address_id BIGINT,
    country_id BIGINT
);
```

---

### 3. Insert Sample Data

```sql
-- Insert countries
INSERT INTO sqllab.country VALUES
(1, 'Czech Republic'),
(2, 'Germany'),
(3, 'India');

-- Insert addresses
INSERT INTO sqllab.address VALUES
(1, 'Main Street 1', 'Prague', 'Prague', '11000', 1),
(2, 'Alexanderplatz 5', 'Berlin', 'Berlin', '10178', 2),
(3, 'MG Road', 'Bangalore', 'Karnataka', '560001', 3);

-- Insert customers
INSERT INTO sqllab.customer VALUES
(1, 'Amit Kumar', 35, 'Prague', 50000, 1, 1),
(2, 'Hans Müller', 42, 'Berlin', 60000, 2, 2),
(3, 'Ravi Sharma', 29, 'Bangalore', 45000, 3, 3);

-- Insert payments
INSERT INTO sqllab.payment VALUES
(1, 1, 1200.50, 'Credit Card', '2025-01-15', 1, 1),
(2, 2, 800.00, 'Bank Transfer', '2025-02-10', 2, 2),
(3, 3, 1500.75, 'UPI', '2025-03-05', 3, 3);
```

---

## ⚙️ Environment Variables

Create a `.env` file in your project root with your Databricks connection details:

```ini
DATABRICKS_SERVER_HOSTNAME=dbc-xxxx.cloud.databricks.com
DATABRICKS_HTTP_PATH=/sql/1.0/warehouses/xxxxxx
DATABRICKS_ACCESS_TOKEN=your_personal_access_token
```

- **Server Hostname**: Found under your SQL Warehouse connection details.  
- **HTTP Path**: Also in SQL Warehouse connection details.  
- **Access Token**: Generate under **User Settings → Access Tokens**.

---

## 📦 Required Packages

```bash
pip install streamlit pandas pydeck requests databricks-sql-connector python-dotenv
```

---

## 🏗️ Architecture

- **Entities/** → Schema‑aligned models (`Customer`, `Address`, `Country`, `Payment`).  
- **Services/** → CRUD logic for each entity.  
- **GeoService/** → Geocoding + map visualization helper.  
- **Presentation/** → Streamlit app (`app.py`) with sidebar filters, tabbed navigation, and Pydeck maps.  

---

## 🏗️ Architecture Overview

```mermaid
flowchart TD
    subgraph UI["Presentation Layer (Streamlit)"]
        A1["Sidebar Controls"]
        A2["Entity Tabs (Customers, Addresses, Countries, Payments)"]
        A3["Pydeck Map Visualization"]
    end

    subgraph Services["Service Layer"]
        S1["CustomerService"]
        S2["AddressService"]
        S3["CountryService"]
        S4["PaymentService"]
        S5["GeoService (Geocoding + Lat/Lon)"]
    end

    subgraph Entities["Entities (Data Models)"]
        E1["Customer"]
        E2["Address"]
        E3["Country"]
        E4["Payment"]
    end

    subgraph DB["Databricks Community Edition"]
        D1["sqllab.customer"]
        D2["sqllab.address"]
        D3["sqllab.country"]
        D4["sqllab.payment"]
    end

    %% Connections
    A1 --> A2
    A2 --> Services
    A3 --> S5

    Services --> Entities
    Services --> DB

    S5 -->|Geocode| A3
    Entities --> DB



---

## 🔑 How to Read It
- **UI Layer (Streamlit)**: Sidebar, tabs, and map visualization.  
- **Service Layer**: CRUD services for each entity + `GeoService` for geocoding.  
- **Entities**: Python classes aligned with Databricks table schemas.  
- **Databricks**: Four tables under `sqllab` schema.  
- **Flow**: User interacts with UI → calls Services → maps to Entities → executes SQL on Databricks → optional geocoding → results visualized in UI.  

---

👉 This diagram will render automatically on GitHub since it supports Mermaid.  

Would you like me to also create a **second diagram** showing the **data flow for a single customer request** (e.g., “Create Customer” → Service → Databricks → UI update → Map)? That would complement the architecture overview nicely.

## 🌟 Features

- CRUD APIs for all entities.  
- Dynamic sidebar with context‑aware search.  
- Streamlit tabs for entity management.  
- Interactive Pydeck map with tooltips for customer locations.  

---

## 🖥️ Running the App

```bash
streamlit run Presentation/app.py
```

---

