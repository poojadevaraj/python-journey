#Abstract classes cannot be instantiated and force subclasses to implement certain methods
#Python supports abstraction using the abc module and abstract classes.

from abc import ABC, abstractmethod
class Animal(ABC):
    def sound(self):
        pass
class Dog(Animal):
    def sound(slef):
        return "Bark"
d1 = Dog()
print(d1.sound())


class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
class Car(Vehicle):
    def start(self):
        return "Car started using key"
class Bike(Vehicle):
    def start(self):
        return "Bike started using self-start"

car = Car()
print(car.start())  

bike = Bike()
print(bike.start())  
