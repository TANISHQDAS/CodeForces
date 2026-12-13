import sys
 
g = sys.stdin.read().split()
n = int(g[0])
i = 1
m = {}
for _ in range(n):
    u = g[i]
    f = int(g[i + 1])
    i += 2
    for _ in range(f):
        p = g[i]
        i += 1
        if p not in m:
            m[p] = set()
        m[p].add(u)
r = [p for p, s in m.items() if len(s) > 1]
print(len(r))
for p in r:
    print(p)