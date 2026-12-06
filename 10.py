n=int(input())
l=list(map(int,input().split()))
alr=[]
max_=max(l)
max_ind=l.index(max_)
c=0
if sum(l)%n!=0:
    print("-1")
else:
    val=sum(l)//n
    for i in range(len(l)):
        if len(alr)==n-1:
            alr=[]
        
        for j in range(len(l)):
        
            if max_ind not in alr:
                alr.append(max_ind)

            if (max_ind+1<n and max_ind+1 not in alr) and (max_ind-1>=0 and max_ind-1 not in alr):
                if l[max_ind+1]<=l[max_ind]:
                    l[max_ind+1]+=1
                    l[max_ind]-=1
                if l[max_ind-1]<=l[max_ind]:
                    l[max_ind-1]+=1
                    l[max_ind]-=1
                if l[max_ind]<l[max_ind+1] or l[max_ind]<l[max_ind-1]:
                    max_=max(l)
                    max_ind=l.index(max_)
            
            elif max_ind+1<n and max_ind+1 not in alr:
                if l[max_ind+1]<=l[max_ind]:
                    l[max_ind+1]+=1
                    l[max_ind]-=1
                if l[max_ind]<l[max_ind+1]:
                    max_=max(l)
                    max_ind=l.index(max_)
            elif max_ind-1>=0 and max_ind-1 not in alr:
                if l[max_ind-1]<=l[max_ind]:
                    l[max_ind-1]+=1
                    l[max_ind]-=1
                if l[max_ind]<l[max_ind-1]:
                    max_=max(l)
                    max_ind=l.index(max_)
            st="".join(str(l))
            if st.count(str(val))!=n:
                c+=1
            print(l,alr)


#print(l)
print(c)
'''n=int(input())
l=list(map(int,input().split()))
s=0
val=sum(l)//n
print(val)
for i in l:
    if i==0:
        s+=val
       
    else:
        s+=(i-(val%i))
    print(s)

print(s)'''