# Used when we want to make error handling with respect to the project
class InvalidAgeError(Exception): # new exception class, inherits the Exception class
    def __init__(self, age):
        self.age = age
        super().__init__(f"Invalid age: {age}. Age cannot be negative.")
age = -5
if age < 0:
    raise InvalidAgeError("Age cannot be negative")