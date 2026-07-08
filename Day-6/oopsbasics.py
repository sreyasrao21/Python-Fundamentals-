'''
Notes:
-> python objects are dynamic by default
-> python allows dynamic attributes, i.e. for an object, we can create new properties even if they aren't present in the class
-> In python classes are objects as well
-> def __init__(self) => pythons constructor equivalent, gets called as soon as object is created
-> when we call an object method, by default the python sends the first argument as the object instance itself, that's why we use self in the first argument
-> python doesn't support constructor overloading
-> __new__() creates the object , __init__() initializes the project

->instance variables = these belong to each individual object , changing one variable, doesn't change the other
->class variable = common to all objects, can be changed via classes or by objects

-> if we change a class variable using object a new instance variable is created
-> if we change a class variable using class, the value for all the objects accessing it also gets changed

-> how objects access data:
    - check if the object has has any property which is called
    - check outside the property in the class properties
    - check the parent class and so on.

-> instance methods = methods which work with instance variables
-> class methods = works only with class variables use @classmethod , cls => current class

-> always change class variables using class methods or they won't adapt to inheritance changes

-> static methods = methods which don't need the class or object and can exist on their own, needs to be called using class but doesn't have cls or self

-> python doesn't have access modifiers as such but they have naming conventions which inform the dev's about the accessibility

-> by default everything in a python class in public

using a single underscore tells that an attribute is protected ex: _salary
using a double underscore tells that an attribute is private ex: __networth

class A, having attribute _x , can still be accessed through A._x
class A, having attribute __x, won't work using A.__x, but it can be accessed using A._A__x

-> @property  makes a method disguised as an attribute with controlled access
-> @property makes an attribute read only , thus we use a setter
->@class_name.setter is used to update the value.

-> make sure the getter and setter are implemented only for _ or __ variables, or else it'll lead to recursion issues, since the setter keeps calling itself
'''

class Student:
    
    schoolName = 'GRIET' # class variable

    @classmethod
    def get_class(cls):
        return cls.schoolName
    
    @staticmethod
    def add(a ,b):
        return a+b
    
    def __init__(self , name ="Unknown" , age = 0):
        self._name = name
        self.age = age
        self._salary = 100000
        self.__gender = 'Male' 

    def greet(self):
        print(f"Hello! {self.name}")

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self , name):
        self._name = name

s = Student
s1 = Student('Sreyas',20)
s2 = s('Alice',19) # is valid, since s and Student point to the same object
print(s1.name, s1.age , s.get_class() , s.add(10,19))
s1.name = 'Sreyas Rao'
print(s1.name)
s1.greet()