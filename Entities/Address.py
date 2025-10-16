class Address:
    def __init__(self, address_id, street, city, state, zip, country_id):
        self.address_id = address_id
        self.street = street
        self.city = city
        self.state = state
        self.zip = zip
        self.country_id = country_id

    def __repr__(self):
        return f"<Address {self.address_id}: {self.street}, {self.city}>"
