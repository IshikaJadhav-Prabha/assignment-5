class Student:
    school = "ABC School"

    def __init__(self, name):
        self.name = name

    @classmethod
    def change_school(cls, new_name):
        cls.school = new_name

    def display(self):
        print(self.name, "-", Student.school)

s1 = Student("Rahul")
s2 = Student("Priya")

Student.change_school("XYZ School")

s1.display()
s2.display()