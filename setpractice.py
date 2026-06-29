s = set()
# add-> adds element into the set
# remove-> removes the key from the set, and throws an error, if the key doesnt exist
# discard-> doesn't give error when a key doesn't exist
for i in range(1,10):
    s.add(i)
s.discard(3)
s.discard(4)
print(*s)

s = sorted(s)
print(*s)