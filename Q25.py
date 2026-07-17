class ATM:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print("Amount Deposited Successfully")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Amount Withdrawn Successfully")
        else:
            print("Insufficient Balance")

    def show_balance(self):
        print("Available Balance :", self.__balance)


a = ATM(10000)

a.show_balance()

a.deposit(2000)

a.show_balance()

a.withdraw(5000)

a.show_balance()