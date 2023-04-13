def validate(c,n):
    power=0
    i=0
    armory=[]
    while(i<len(c)):
        if c[i]==0 and i!=0:
            power+=c.pop(max(c[0:i]))
            i-=1
    print(power)



t = int(input())
for _ in range(t):
    n=int(input())
    c=list(map(int, input().split()))
    #c.reverse()
    validate(c,n)


