# class contains another class
class Address:
    def __init__(self,street,state,pincode):
        self.street = street
        self.state = state
        self.pincode = pincode

    def __str__(self):
        return f"{self.street},{self.state},{self.pincode}"
    
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        self.address = None

    def set_address(self,street,state,pincode):
        self.address = Address(street,state,pincode)

    def __str__(self):
        add_str = self.address if self.address else "No address"
        return f"{self.name},{self.age}\nAddress: {add_str}"
    
person = Person('Alice',25)
person.set_address('test','new_test',"1245")
print(person)