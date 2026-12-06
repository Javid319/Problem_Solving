# 1 4 W 0 6 2 Wd 1 1 Nb 0 0 4 2

l=input().split()
runs=0
wickets=0
overs=0
balls=0
scores=[]
for i in l:
    if i.isdigit():
        runs+=int(i)
        balls+=1
        if balls%6==0:
            scores.append(runs)
    elif i=="W":
        wickets+=1
        balls+=1
        if balls%6==0:
            scores.append(runs)
    elif i=="Nb" or i=="Wd":
        runs+=1
        
scores.append(runs)
''''div=balls%6
if overs==0:
   overs = balls//6
else:
    '''

overs = balls//6
rem_balls=balls%6
if not rem_balls:
    for i in range(overs):
        print("Over ",i+1,":",-(sum(scores[:i])-scores[i]),"runs,","Score ",scores[i],"/"+str(wickets))
else:
    for i in range(overs):
            print("Over ",i+1,":",-(sum(scores[:i])-scores[i]),"runs,","Score "+str(scores[i])+"/"+str(wickets))
    print("Over ",overs+1,"(",rem_balls,"balls )",":",runs,"runs,","Score "+str(scores[-1])+"/"+str(wickets))
