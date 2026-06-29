# args and kwargs are variable length arguments
def func(*args):
    return sum(args)

print(func(1,2,3,4,5))