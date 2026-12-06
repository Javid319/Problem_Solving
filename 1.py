cap=int(input())
n=int(input())
l=list(map(int,input().split()))

sum_wt=0
c=0

for i in range(n):
    if l[i]<=cap and sum_wt+l[i]<=cap:
        sum_wt+=l[i]
        c+=1
    else:
        break

if c==n:
    print("ALL IN ",sum_wt)
else:
    print(c," ",sum_wt," Waiting ",n-c)