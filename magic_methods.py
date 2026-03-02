#Magic methods are automatically called by Python in certain situations,special built-in methods that start and end with __
class Student:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Student Name: {self.name}"

s = Student("Pooja")
print(s)