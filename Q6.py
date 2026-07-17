class Mobile:
    def __init__(self, company, model):
        self.company = company
        self.model = model

    def display(self):
        print("Company:", self.company)
        print("Model:", self.model)

m = Mobile("Samsung", "Galaxy S24")
m.display()