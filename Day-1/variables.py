a,b = map(int,input("Enter the values of a and b: ").split()) # input of multiple variables

lis = list(map(int,input("Enter the values: ").split()))
# print(*lis)

#ternary assignment
max_val = a if a>b else b
print(max_val)

#python allows chained comparisons
for i in range (10):
    if 5<i<8 :
        print(i)