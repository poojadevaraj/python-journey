#Encapsulation in Python means bundling data (variables) and methods (functions) inside a class, while restricting direct access to some parts of the object.
class Employee:
    def __init__(self):
        self.name = "abc"                  #public
        self._age = 30                     #protected - underscore
        self.__designation = "testing"     #private - double underscore,
    def show(self):
        print("Name :",self.name)
        print("Age :",self.age)
        print("Designation :",self.designation)
e1 = Employee()
print(e1.name)
print(e1._age)
print(e1._Employee__designation)    #name mangled access
