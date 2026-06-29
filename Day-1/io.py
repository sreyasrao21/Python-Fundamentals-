import sys

#input() returns a string
a = input()

#to input a number
num = int(input("Enter a num: "))

#inputting multiple strings at once
str1 , str2 = input().split()

# to input multiple integer values at once
b , c = map(int,input("Enter values: ").split())

#to input a list
lis = list(map(int, input("Enter the values of the list").split()))

#input characters as list from a string
charLis = list(input("Enter the string"))

sys.stdout.write("Hello") #faster write operation, doesn't print a newline automatically