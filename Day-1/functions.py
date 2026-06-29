# no arguments and no return type
def func():
    print("This is a function")

# arguments present but no return type
def func1(a , b):
    print("Sum of the numbers is",sum([a,b]))

# arguments are present and return type is present
def func2(a,b):
    return a+b

# default arguments
def func3(name = 'Guest'):
    print('Welcome back',name)

# multiple return values
def func():
    return 5,3