buttons=['abc','def','ghi','jkl','mno','pqrs','tuv','wxyz']
st=list(input())
print(st)
sp=st.count(" ")
sum=0
alr=[]
for i in st:
    if i==' ':
        print("0",end=" ")
    else:
        for j in range(len(buttons)):
            
            if i in buttons[j]:
                ind=buttons[j].index(i)
                print(str(j+2)*(ind+1),end=" ")
                if buttons[j] not in alr:
                    alr.append(buttons[j])
                    
                    sum+=(ind+1)
                else:
                    sum+=(ind+1)
                    sum+=2

            
       
            
print()
print(sum+sp)