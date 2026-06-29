from collections import deque
from math import sqrt as sq
from random import randint
from collections import defaultdict as map
mp = map(int)

list = [10,9,8,7,6,5,4,3,2,1]
list.sort()
print(*list)


name = "Sreyas Rao"
for i in name:
    if i not in (" "):
        mp[i]+=1
for c,f in mp.items():
    print(c,f)