# module -> a single python file (.py) containing code
# package -> a directory containing multiple modules

'''
Modules help us:
organize problems
reuse code
reduce duplication and easier code to maintain
'''
def add (a , b):
    return a + b

def sub(a , b):
    return a -b 

passKey = 1234

class Greetings:
    def greet(self):
        print("Hello from the other side")

print("this runs always")

if __name__ == "__main__":
    print("runs only when this file is being run and not being imported")