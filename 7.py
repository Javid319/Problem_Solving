n=int(input())
total_words=int(input())
l=input().split()
alr=['0']
v=0
err=True
prev=0
c=0
for i in range(len(l)):
    
    
    v=l[i]
    
    if l[i] not in alr:
        prev=alr[-1]
        alr.append(l[i])
    if prev[-1] != v[0]:
        c+=1
        if c>1:
            err=False  
            if (i+1) > n:
                if (i+1)%n!=0:
                    print(f"Player {(i+1)%n} losses at turn {i+1} : WRONG START")
                else:
                    print(f"Player {(i+1)//n+1} losses at turn {i+1} : WRONG START")
                break
             
            else:
                print(f"Player {i+1} losses at turn {i+1} : WRONG START")
                break
                
    
    elif len(l[i]) < 3:
        err=False
        if (i+1) > n :
            if (i+1)%n!=0:
                print(f"Player {(i+1)%n} losses at turn {i+1} : TOO SHORT")
            else:
                print(f"Player {(i+1)//n+1} losses at turn {i+1} : TOO SHORT")
            break
        else:
            print(f"Player {i+1} losses at turn {i+1} : TOO SHORT")
            break
        

    else:
        if (i+1)>n :
            if (i+1)%n!=0:
                print(f"Player {(i+1)%n} losses at turn {i+1} : Repeated")
                
            else:
                print(f"Player {(i+1)//n+1} losses at turn {i+1} : Repeated")
            err=False  
        else:  
            print(f"Player {i+1} losses at turn {i+1} : Repeated")
            err=False
if err:
    max_=0
    m=0
    for i in l:
        if len(i)>max_:
            max_=max(max_,len(i))
            m=i
    print("No one lost. Longest word:",m)