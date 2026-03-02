class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def detail(self):
        return f"Name is {self.name}"
    
    def static(age):
        return age>=20
    
s1 = Student("test",25)
print(s1.detail())
print(Student.static(25))
    
    
