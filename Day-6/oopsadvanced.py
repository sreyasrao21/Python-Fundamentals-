'''
inheritance sends across all the properties and methods from the parent class to the child class

->super() -> It's not the legit parent of the class, rather it's the MRO parent of the class
    A
   / \
  B   C
   \ /
    D

MRO is generated using the C3 Linearization algorithm

to view mro => print(className.mro()) or print(className.__mro__)

MRO order is D B C A object, object is by default the highest preceeding class every class created will be a child of object class
 *****super of B is C not A*****

-> we should also maintain the parent constructors in the child classes

->Python follows MRO (method resolution order)
checks from lowest to highest in classes, if multiple classes in one level then from left to right in the order they were declared

->Duck typing = can call a method even if its not from its own object as long as the method is present in the required class
  duck typing is dynamic

->python doesn't require inheritance for polymorphism   

->python uses last definition wins policy, so that's the reason it doesn't allow method overloading

-> Name mangling: A.__name becomes A._A__name

->ENCAPSULATION: how do we protect and control data
->ABSTRACTION: how do we remove unnecessary complexity
->POLYMORPHISM: same method performing different operations for different needs
->INHERITANCE: resuing parent code, instead of redefining everything

->Python provides abstraction using abc (abstract base classes).
  It has two modules
  1. ABC, which is to be inherited by the abstract class in order to maintain the metadata regarding the abstract features
  2. abstractmethod, which mandates that the method has to be overriden by atleast one class in the MRO chain
if an abstract method doesn't get overridden anytime in its MRO, then the class cannot be instantiated


Dunder methods (double underscore methods) : special methods that help python objects behave like built-in python types

__str__(self): how i appear to the user

__repr__(self): representation , how i appear to the developer (debugging)

__eq__(self): how python compares 2 objects

__hash__(self): used to set the hash value NOTE: always keep in mind about hash whenever eq is being changed

__len__(): len([1,2,3]) => __len__([1,2,3]) 

__getitem__(idx) => obj[0]  => obj.__getitem__(idx)

__setitem__(idx , value) => obj[0] = x => obj.__setitem__(idx, value)

__contains__() => val in obj => obj.__contains__(val)



-> composition: a car creates an object called engine inside it rather than inheriting it

inheritance: is-a ex: Dog is an animal so inherit animal in dog

composition: has-a ex: car has an engine so invoke an engine object in car

--> always prefer composition over inheritance

SOLID Principles

The foundation of professional OOP design:

S — Single Responsibility Principle -> a class should focus on one single job
O — Open/Closed Principle -> able to add new behaviour without rewritting existing code
L — Liskov Substitution Principle -> a child class should be replacable with the parent class such that if we use child class in place of parent class the code doesn't break
I — Interface Segregation Principle -> Don't force classes to implement things they don't need
D — Dependency Inversion Principle -> Don't hardcode dependencies: 

Principle	Meaning
S	One class = one job
O	Add features without changing old code
L	Child classes must behave like parents
I	Don't force unnecessary methods
D	Depend on abstractions, not concrete things


dataclass => when a class is used only to store properties(data)
python automatically creates init , repr , eq

'''

from abc import ABC , abstractmethod
from dataclasses import dataclass

class Animal:

    def __init__(self, name):
        self._name = name

    def speak(self):
        print("The Animal is speaking")

class Dog(Animal):

    def __init__(self , name , breed):
        super().__init__(name)
        self._breed = breed

    def bark(self):
        print("Woof!")

    def speak(self):
        super().speak() # calls the parent speak() method
        print(f"{self._name} Barks") # method overriding
    
    def __str__(self):
        return f"This is {self._name} the dog."

    def __repr__(self):
        return f"Name: {self._name} Breed: {self._breed}"
    
    def __eq__(self , other):
        # s1 == s2 => s1.__eq__(s2)
        return self._name == other._name and self.breed == other.breed
    
    def __hash__(self):
        # 2 equal objects based on __eq__ should have the same hash
        return hash(self._name)
    

# duck typing
def make_sound(obj):
    obj.speak()

d1 = Dog("Max" , "Labrador")
print(d1)
print(repr(d1))
d1.speak()
d1.bark()

make_sound(Animal("Lucy"))
make_sound(Dog("Max" , "Pug"))

#polymorphism without inheritance
class CreditCard:
    def pay(self):
        print("Paid by card")

class UPI:
    def pay(self):
        print("Paid by UPI")

class Cash:
    def pay(self):
        print("Paid with cash")


def checkout(method):
    method.pay()

class vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def func(self):
        print("Python allows code for abstract methods, thought they have to be overwritten")
    
    def func1(self):
        print("python allows abstract classes to have normal methods as well")

class car:
    def start(self):
        print("Abstract method changed")
    
    def func(self):
        super().func(self)

c = car()
c.start()

# dataclass example

@dataclass(frozen = True) # frozen makes the variables immutable
class employee:
    name: str
    age: int
    grade: int

e1 = employee('Sreyas' , 20 , 9)