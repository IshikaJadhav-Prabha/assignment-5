class Shape:

    def message(self):
        print("This is Shape Class")

class Circle(Shape):

    def draw(self):
        print("Drawing Circle")

class Rectangle(Shape):

    def draw(self):
        print("Drawing Rectangle")

c = Circle()
c.message()
c.draw()

r = Rectangle()
r.message()
r.draw()