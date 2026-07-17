class Employee:

    def __init__(self):
        self.__salary = 30000

    def set_salary(self, salary):
        self.__salary = salary

    def get_salary(self):
        return self.__salary

e = Employee()

print("Old Salary:", e.get_salary())

e.set_salary(45000)

print("New Salary:", e.get_salary())