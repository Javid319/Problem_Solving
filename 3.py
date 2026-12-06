import sys
sys.setrecursionlimit(2000)

def pal(n):
    v=True 
    temp=n  
    while v:
        st=0
        l=len(str(n))
        
        for i in range(l):
            dig=n%10
            st+=dig*(10**(l-1))
            n//=10
            l-=1
        if st==temp:
            v=False
            return temp
        n=temp+1
        #print(n)
        return pal(n)
        
        

n=int(input())
l=[]
for i in range(n):
    l.append(int(input()))

for i in l:
    if i==999999:
        print("000000",1)
    else:
        v=pal(i+1)
        print(v,v-i)

