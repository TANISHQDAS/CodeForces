t=int(input())
for _ in range(t):
    n,x=map(int,input().split())
    a=list(map(int,input().split()))
    p=0
    s=''
    for i in a:
        b=[(i,'-'),(i+x,'+'),(i*x,'*')]
        b.sort()
        for j,k in b:
            if j>=p:
                p=j
                s+=k
                break
        else:
            s='-1'
            break
    print(s)