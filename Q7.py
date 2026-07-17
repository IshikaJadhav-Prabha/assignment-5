class Company:
    company_name = "TCS"

    def __init__(self, employee):
        self.employee = employee

    def display(self):
        print("Employee:", self.employee)
        print("Company:", Company.company_name)

e1 = Company("Rahul")
e2 = Company("Priya")

e1.display()
e2.display()