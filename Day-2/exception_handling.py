#used to avoid runtime errors
try:
    num = int(input())
    print(num/0)
except ValueError:
    print("please enter an integer")
except ZeroDivisionError:
    print("Cannot divide by 0.")
finally:
    #this block executes always, irresecpective of an error being encountered or not
    print("Done")

#raise
# we alter a pre existing error and alter its use
age = int(input())
if age< 0:
    raise ValueError("Age cannot be negative")

'''
Errors:

ZeroDivisionError->division by 0
ValueError-> value correct, but type invalid
TypeError->operations done on wrong data types
IndexError->out of bounds index operation
KeyError->dict key is not present in the dict
NameError->when variable is not defined previously
AttributeError->When an object doesn't have a particular data type
FileNotFoundError->Occurs when file doesn't exist
ImportError->when an invalid module is imported
IndentationError->occurs when indentation is incorrect
OverflowError->when number is too large
RuntimeError-> generic runtime error
'''


try:
    num = int(input())
    print(10 / num)
except Exception as e:
    print("Error occurred:", e)