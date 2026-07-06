'''
#either we can import individual components or entire module
from modules_prac import add , sub

print(add(1,2))
print(sub(1 , -10))

#importing entire module
import modules_prac

print(modules_prac.add(4,3))

#we can custom import as well
from modules_prac import add as a , sub as b

print(a(1,2))
print(b(1 , -10))

# we can also import entire functions present in the module
from modules_prac import *
print(add(1,3))

#importing variables
from modules_prac import passKey
print(passKey)

#importing classes
from modules_prac import Greetings
g = Greetings()
g.greet()

'''
