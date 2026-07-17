class Library:

    def __init__(self, book_name, author):
        self.book_name = book_name
        self.author = author

    def display(self):
        print("Book Name :", self.book_name)
        print("Author :", self.author)

book = Library("Python Programming", "ABC")

book.display()