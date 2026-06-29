str = "Hello world"
print(len(str)) #returns the number of characters in the string
print(str.upper()) #converts everything to uppercase
print(str.lower()) #converts everything to lowercase
print(str.title()) #converts the first letter of each word to uppercase
print(str.strip()) #removes both preceeding and trailing spaces
print(str.lstrip()) #removes preceeding(left) whitespaces
print(str.rstrip()) #removes trailing(right) whitespaces
print(str.count('d')) #returns count of occurrances of a particular substring/letter
print(str.isalpha()) #returns true if all the characters in the string are alphabets
print(str.isdigit()) #returns true if all the characters in the string are alphabets
print(str.isalnum()) #returns true if all the characters in the string are either numbers or alphabets
print(str.swapcase()) #toggles the case of all the characters in the string