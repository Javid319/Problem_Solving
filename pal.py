n=99989
rev=0
l=len(str(n))
print(l)
for i in range(len(str(n))):
    dig=n%10
    rev+=dig*(10**(l-1))
    print(dig , rev)
    n//=10
    l-=1
print(rev)