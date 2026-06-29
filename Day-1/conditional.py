# python allows chaining comparisons
for i in range(10):
    if 3<i<7:
        print("In-Range")

# Falsy Values in python are
Falsy = [0,"",'',[],{},None]

# any() -> returns true if any 1 items in an interable is true
if any(Falsy):
    print("Atleast 1 True value present in the list")
if all(Falsy):
    print("All the elements in the list are true")