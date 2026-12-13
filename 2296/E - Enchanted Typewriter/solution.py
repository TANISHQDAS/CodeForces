import sys
from collections import deque
 
v = set("AEIOU")
g = sys.stdin.read().split()
t = int(g[0])
o = []
for s in g[1 : t + 1]:
    d = deque(s)
    a = []
    r = 0
    k = 1
    while d:
        b = d[-1] if not r else d[0]
        f = d[0] if not r else d[-1]
        if b not in v:
            a.append(d.pop() if not r else d.popleft())
        elif f in v:
            a.append(d.popleft() if not r else d.pop())
            r ^= 1
        else:
            k = 0
            break
    o.append("".join(reversed(a)) if k else "-1")
print("
".join(o))