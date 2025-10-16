from db.databricks_connector import execute_query
from Entities.Country import Country

class CountryService:

    @staticmethod
    def create_country(country: Country):
        # Generate next ID
        rows = execute_query("SELECT COALESCE(MAX(country_id), 0) + 1 FROM sqllab.country")
        new_id = rows[0][0]

        query = """
        INSERT INTO sqllab.country (country_id, country_name)
        VALUES (?, ?)
        """
        return execute_query(query, [
            new_id,
            country.country_name
        ])

    @staticmethod
    def get_country(country_id: int):
        query = "SELECT country_id, country_name FROM sqllab.country WHERE country_id = ?"
        rows = execute_query(query, [country_id])
        if rows:
            return Country(*rows[0])
        return None

    @staticmethod
    def list_countries(limit=10):
        query = f"SELECT country_id, country_name FROM sqllab.country ORDER BY country_id LIMIT {limit}"
        rows = execute_query(query)
        return [Country(*row) for row in rows]

    @staticmethod
    def update_country(country_id: int, country: Country):
        query = """
        UPDATE sqllab.country
        SET country_name=?
        WHERE country_id=?
        """
        return execute_query(query, [
            country.country_name,
            country_id
        ])

    @staticmethod
    def delete_country(country_id: int):
        query = "DELETE FROM sqllab.country WHERE country_id=?"
        return execute_query(query, [country_id])
