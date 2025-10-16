class Payment:
    def __init__(self, payment_id, customer_id, amount, mode, payment_date, address_id, country_id):
        self.payment_id = payment_id
        self.customer_id = customer_id
        self.amount = amount
        self.mode = mode
        self.payment_date = payment_date
        self.address_id = address_id
        self.country_id = country_id

    def __repr__(self):
        return f"<Payment {self.payment_id}: {self.amount} by {self.mode}>"
