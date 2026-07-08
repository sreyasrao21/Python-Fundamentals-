'''
Decorators are used when you want to repeat a function with another function multiple times
'''
def my_decorator(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

@my_decorator
def func():
    print("Hello! World")

# func = my_decorator(func) -> internally python treats it like this

func()