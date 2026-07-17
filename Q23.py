class School:

    school_name = "ABC School"

    def __init__(self, student_name):
        self.student_name = student_name

    @classmethod
    def change_school(cls, name):
        cls.school_name = name

    def display(self):
        print("Student :", self.student_name)
        print("School :", School.school_name)

s1 = School("Rahul")
s2 = School("Priya")

School.change_school("XYZ School")

s1.display()
s2.display()