#methods/functions/operators with the same name that can be executed on many objects or classes
class Car:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model
    def move(self):
        print("Drive")
class Boat:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model
    def move(self):
        print("Sail")
c1 = Car("test","abc")
b1 = Boat("testing",'xyz')     
for x in (c1,b1):
    x.move()