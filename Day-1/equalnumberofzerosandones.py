from collections import defaultdict
mp = defaultdict(int)
s = input()
mp[0] = -1
counter = ans = 0
for idx,i in enumerate(s):
    counter += (1 if i=='1' else -1)
    if counter in mp:
        ans = max(ans , idx - mp[counter])
    else:
        mp[counter] = idx
print(ans)