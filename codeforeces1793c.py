
def validate(c,l,r):
    mn=1
    mx=r+1
    #we are given n numbers always from 1 to n , max will be n at the start and min 0
    #no need to check list for max / min
    #when an edge of the subseg is min just increase min and opposite for max
    while(l!=r):
        if c[l] == mn:
            l+=1
            mn+=1
            continue 
        if c[l] == mx:
            l+=1
            mx-=1
            continue
        if c[r] == mn:
            r-=1
            mn+=1
            continue
        if c[r] == mx:
            r-=1
            mx-=1
            continue
        print(str(l+1)+" "+str(r+1)) #condtions met
        return
    print("-1")
    return




t = int(input())
for _ in range(t) :
  u = int(input())
  c = [int(x) for x in input().split()]
  validate(c,0,len(c)-1)
