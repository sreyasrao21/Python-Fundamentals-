# builtin modules -> come pre loaded with python, we don't need to install it again using pip
import math # math module of python

# print(math.sqrt(25))
# print(math.pow(3,2))
# print(math.ceil(3.4))
# print(math.floor(3.4))
# print(math.pi)
# print(math.factorial(3))


import random # used for random number generation or random selection
# print(random.randint(1,10))
# print(random.choice([1,2,3,4,5]))

from datetime import datetime # used to work with date and times
now = datetime.now()
# print(now)
# print(now.year)
# print(now.month)
# print(now.day)
# print(now.date())

import os # used to interract with the operating system
# print(os.getcwd()) #current working directory
# print(os.listdir()) #ls in current directory
# print(os.path.exists("prac.txt"))

import sys
# info about interpreter and command line arguments
# print(sys.version)
# sys.exit("Error Occured") 
# sys.exit() # is same as sys.exit(0)
# sys.exit(0)

import statistics #statistical inbuilt module in python
# ls = [1,2,3,4,5]
# print(statistics.mean(ls))
# print(statistics.median(ls))
# print(statistics.mode(ls))

from pathlib import Path # better version of os.path
p = Path("modules_prac.py")
print(p.exists())
print(Path.cwd())