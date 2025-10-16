from db.databricks_connector import execute_query
from Entities.Address import Address

class AddressService:

    @staticmethod
    def create_address(address: Address):
        # Generate next ID
        rows = execute_query("SELECT COALESCE(MAX(address_id), 0) + 1 FROM sqllab.address")
        new_id = rows[0][0]

        query = """
        INSERT INTO sqllab.address (address_id, street, city, state, zip, country_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """
        return execute_query(query, [
            new_id,
            address.street,
            address.city,
            address.state,
            address.zip,
            address.country_id
        ])

    @staticmethod
    def get_address(address_id: int):
        query = """
        SELECT address_id, street, city, state, zip, country_id
        FROM sqllab.address
        WHERE address_id = ?
        """
        rows = execute_query(query, [address_id])
        if rows:
            return Address(*rows[0])
        return None

    @staticmethod
    def list_addresses(limit=10):
        query = f"""
        SELECT address_id, street, city, state, zip, country_id
        FROM sqllab.address
        ORDER BY address_id
        LIMIT {limit}
        """
        rows = execute_query(query)
        return [Address(*row) for row in rows]

    @staticmethod
    def update_address(address_id: int, address: Address):
        query = """
        UPDATE sqllab.address
        SET street=?, city=?, state=?, zip=?, country_id=?
        WHERE address_id=?
        """
        return execute_query(query, [
            address.street,
            address.city,
            address.state,
            address.zip,
            address.country_id,
            address_id
        ])

    @staticmethod
    def delete_address(address_id: int):
        query = "DELETE FROM sqllab.address WHERE address_id=?"
        return execute_query(query, [address_id])
