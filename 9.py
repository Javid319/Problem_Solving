n=int(input())
l=list(map(int,input().split()))
alr=[]
prox=0

abs=[]
for i in range(len(l)):
    if l[i] not in alr and (l[i]>0 and l[i]<=n):
        alr.append(l[i])
    elif l[i]>n or l[i] in alr or l[i]<=0:
        prox+=1
    
    if i+1 not in l:
        abs.append(i+1)
print(prox,abs)