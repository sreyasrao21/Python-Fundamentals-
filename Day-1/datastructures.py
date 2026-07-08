from collections import  defaultdict , deque
import heapq

'''
ls.sort() sorts the actual list
sorted(ls) returns a copy of the sorted list, it is used mostly for immutable objects
'''
#slicing-> iterable[start, stop, step]
# list->dynamic array, can grow and shrink, mutable
lis = []
lis.append(15)
lis.append(30)
lis.append(45)
lis.pop()   # deletes the last element of the list
lis.clear() # delete all the elements
lis.count(2) # returns the count of target in the list
lis.reverse() # reverses the list
lis.sort() # sorts the list
lis.sort(reverse = True) #sorts in descending order
lis.copy() # returns a shallow copy
print(*lis)

#tuple-> fixed length array, immutable
t = (1,2,3)
t1 = (4) # wrong, it is treated like an integer
t2 = (4,) # correct way to initialize a tuple of size 1
print(t)
t = t + t2
t.count(2) # returns all the occurances of the target in the tuple
print(t)

#hash set
st = set()
st.add(1)
st.add(2)
st.remove(2) # returns an error if the target is not present in the set
st.discard(2) # doesn't return an error in case the target is not present in the set
if 1 in st:
    print("1 is present in the set")

#default dict-> much safer than the inbuilt dict
mp = defaultdict(int) #int represents the value, not the key
mp['a'] =  1
del mp['a'] # to delete a key, may return error, if a key is not there in the hash map
mp.pop('a',None) # if 'a' exists in the map then it deletes it, otherwise no error is thrown.
if 'a' in mp:
    print(mp['a'])

#strings->immutable sequence of characters, this is done to reduce space complexity, multiple similar strings point to the same memory location
str = "hello"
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

#deque has to be imported from collections
dq = deque()
dq.append(1)
dq.appendleft(2)
dq.appendleft(3)
dq.pop()
dq.popleft()
dq.count(2) #returns the count of ocurrances of target value
dq.reverse()
dq.copy() # creates a shallow copy

# priority queue (min Heap) uses the list data structure to store elements in a sorted fashion: have to import it as well from the collections package
# we can either push each one as a heap, or we can convert a list directly into a heap
ls = [5,3,4,2,1]
#heapify converts the list to a heap
heapq.heapify(ls)
heapq.heappush(ls,10)
smallest = heapq.heappop(ls) # pops and returns the smallest element in the heap

#tuple unpacking
t = (1,2,3)
a , b , c = t
# also we can perform extended unpacking , only 1 * is allowed in an unpacking
a , *b , c = [1,2,3,4,5]
print(a)
print(b)
print(c)