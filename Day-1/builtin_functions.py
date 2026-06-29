#map(function,iterable)->applies function to every element of the iterable, returns a list of type map, we need to convert it back list
ls = [1,2,3,4,5]
ls = list(map(lambda x: 4*x , ls))
a = [1,2,3]
b = [4,5,6]
#multiple iterables
c = list(map(lambda x,y : x+y , a,b))
print(*c)
print(*ls)

#filter()-> keeps only elements for which the functions return values are true, returns a list of type filter, we need to convert it back to list
ls1 = [1,2,3,4,5,6,7,8,9,10]
ls1 = list(filter(lambda x: x%2 , ls1))
print(type(ls1))
print(*ls1)