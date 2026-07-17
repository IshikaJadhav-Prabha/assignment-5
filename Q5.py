class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def display(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print()

b1 = Book("Python", "ABC")
b2 = Book("Java", "XYZ")
b3 = Book("AI", "PQR")

b1.display()
b2.display()
b3.display()