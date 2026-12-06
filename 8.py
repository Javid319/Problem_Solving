n=int(input())
l=list(map(int,input().split()))
max_=0
le=0
c=0
while le<len(l)-1:
    c=0
    for r in range(le+1,len(l)):
        if l[le]<=l[r]:
            print(l[r])
            c+=1
            max_=max(c,max_)
            #print(max_)
        else:
            #print("1111111111111")
            le+=1
            break


print(max_)
        
    
