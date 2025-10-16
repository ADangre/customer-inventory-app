from db.databricks_connector import execute_query
from Entities.Customer import Customer

class CustomerService:

    @staticmethod
    def create_customer(customer: Customer):
        # Get the next available CustID
        rows = execute_query("SELECT COALESCE(MAX(CustID), 0) + 1 FROM sqllab.Customer")
        new_id = rows[0][0]

        query = """
        INSERT INTO sqllab.Customer (CustID, CustName, Age, City, Salary, address_id, country_id)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        return execute_query(query, [
            new_id,
            customer.CustName,
            customer.Age,
            customer.City,
            customer.Salary,
            customer.address_id,
            customer.country_id
        ])

    @staticmethod
    def get_customer(cust_id: int):
        query = "SELECT * FROM sqllab.Customer WHERE CustID = ?"
        rows = execute_query(query, [cust_id])
        if rows:
            row = rows[0]
            return Customer(*row)
        return None

    @staticmethod
    def list_customers(limit=10):
        query = f"SELECT * FROM sqllab.Customer ORDER BY CustID LIMIT {limit}"
        rows = execute_query(query)
        return [Customer(*row) for row in rows]

    @staticmethod
    def update_customer(cust_id: int, customer: Customer):
        query = """
        UPDATE sqllab.Customer
        SET CustName=?, Age=?, City=?, Salary=?, address_id=?, country_id=?
        WHERE CustID=?
        """
        return execute_query(query, [
            customer.CustName,
            customer.Age,
            customer.City,
            customer.Salary,
            customer.address_id,
            customer.country_id,
            cust_id
        ])

    @staticmethod
    def delete_customer(cust_id: int):
        query = "DELETE FROM sqllab.Customer WHERE CustID=?"
        return execute_query(query, [cust_id])
