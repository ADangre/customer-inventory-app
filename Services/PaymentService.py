from db.databricks_connector import execute_query
from Entities.Payment import Payment

class PaymentService:

    @staticmethod
    def create_payment(payment: Payment):
        # Generate next ID
        rows = execute_query("SELECT COALESCE(MAX(payment_id), 0) + 1 FROM sqllab.payment")
        new_id = rows[0][0]

        query = """
        INSERT INTO sqllab.payment (payment_id, customer_id, amount, mode, payment_date, address_id, country_id)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        return execute_query(query, [
            new_id,
            payment.customer_id,
            payment.amount,
            payment.mode,
            payment.payment_date,
            payment.address_id,
            payment.country_id
        ])

    @staticmethod
    def get_payment(payment_id: int):
        query = """
        SELECT payment_id, customer_id, amount, mode, payment_date, address_id, country_id
        FROM sqllab.payment
        WHERE payment_id = ?
        """
        rows = execute_query(query, [payment_id])
        if rows:
            return Payment(*rows[0])
        return None

    @staticmethod
    def list_payments(limit=10):
        query = f"""
        SELECT payment_id, customer_id, amount, mode, payment_date, address_id, country_id
        FROM sqllab.payment
        ORDER BY payment_id
        LIMIT {limit}
        """
        rows = execute_query(query)
        return [Payment(*row) for row in rows]

    @staticmethod
    def update_payment(payment_id: int, payment: Payment):
        query = """
        UPDATE sqllab.payment
        SET customer_id=?, amount=?, mode=?, payment_date=?, address_id=?, country_id=?
        WHERE payment_id=?
        """
        return execute_query(query, [
            payment.customer_id,
            payment.amount,
            payment.mode,
            payment.payment_date,
            payment.address_id,
            payment.country_id,
            payment_id
        ])

    @staticmethod
    def delete_payment(payment_id: int):
        query = "DELETE FROM sqllab.payment WHERE payment_id=?"
        return execute_query(query, [payment_id])
