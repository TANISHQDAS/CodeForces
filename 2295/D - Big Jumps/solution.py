t=int(input())
for _ in range(t):
    n=int(input())
    s=input()
    h=v=0
    a=b=''
    z=0
    for c in s:
        if c in 'LR':
            if h and c!=a:
                z+=h
            h+=1
            a=c
            v=0
        else:
            if v and c!=b:
                z+=v
            v+=1
            b=c
            h=0
    print(z)