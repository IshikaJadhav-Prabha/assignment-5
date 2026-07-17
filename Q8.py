class Product:
    tax_rate = 0.18

    def __init__(self, price):
        self.price = price

    def final_price(self):
        total = self.price + (self.price * Product.tax_rate)
        print("Final Price:", total)

p = Product(1000)
p.final_price()