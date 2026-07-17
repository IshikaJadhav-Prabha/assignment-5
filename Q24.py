class Product:

    def __init__(self, name, price):
        self.name = name
        self.price = price


class Shopping(Product):

    def display(self):
        print("Product :", self.name)
        print("Price :", self.price)

item = Shopping("Laptop", 50000)

item.display()