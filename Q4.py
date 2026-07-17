class BankAccount:
    def __init__(self):
        self.balance = 1000

    def deposit(self, amount):
        self.balance += amount
        print("Balance after Deposit:", self.balance)

    def withdraw(self, amount):
        self.balance -= amount
        print("Balance after Withdraw:", self.balance)

b = BankAccount()
b.deposit(500)
b.withdraw(300)