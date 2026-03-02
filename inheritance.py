class Mammal:
    def __init__(self,name,species):
        self.name = name
        self.species = species
    def walk(self):
        print("Walk")
class Dog(Mammal):
    def __init__(self,name,breed):
        super().__init__(name,"Dog")
        self.breed = breed
    def bark(self):
        print("Bark")
#class Cat(Mammal):
#    pass

dog = Dog("hi","test")
dog.bark()
dog.walk()