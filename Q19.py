class BankAccount:

    def __init__(self):
        self.__balance = 1000

    def deposit(self, amount):
        self.__balance += amount

    def display(self):
        print("Balance:", self.__balance)

b = BankAccount()

b.deposit(500)

b.display()