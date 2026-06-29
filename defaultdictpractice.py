from collections import defaultdict as ddict
mp = ddict(int)
name = "sreyas rao"
for i in name:
    if i != ' ':
        mp[i]+=1

# to iterate over the values:
# for c,f in mp.items():
#     print(c,f)

# to sort the values like how its stored in c++ map
mp = ddict(int,sorted(mp.items()))

for c,f in mp.items():
    print(c,f)