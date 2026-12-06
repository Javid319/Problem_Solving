st=input()
l=0
max_=0
ind=0
for r in range(len(st)):
    if st[r]=='0':
        l=r
        
        while(r!=len(st)):
            if st[r]=='0':
                r+=1
            else:
                break
   
        if (r-l) > max_:
            ind=l
        max_=max(max_,r-l)
        

if ind==0:
    print("ALL LIT")
else:
    print(max_,ind+1)