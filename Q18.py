class Person:

    def __init__(self):
        self.__salary = 50000

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        self.__salary = salary

p = Person()

print("Salary:", p.get_salary())

p.set_salary(60000)

print("Updated Salary:", p.get_salary())