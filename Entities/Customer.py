class Customer:
    def __init__(self, CustID, CustName, Age, City, Salary, address_id, country_id):
        self.CustID = CustID
        self.CustName = CustName
        self.Age = Age
        self.City = City
        self.Salary = Salary
        self.address_id = address_id
        self.country_id = country_id

    def __repr__(self):
        return f"<Customer {self.CustID}: {self.CustName}>"
