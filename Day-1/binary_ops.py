# bin() returns a string of the number in binary format having prefix 0b i.e. bin(5) returns 0b101
#using this string, we can perform bit operations like clz, ctz , popcount
print(bin(11))
print(bin(11)[2:])
# there is also a bitcount() function
x = 13
print(x.bit_count())