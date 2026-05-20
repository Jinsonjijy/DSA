x=int(input("enter the number"))
rev=0
sign=-1 if x<0 else 1
x*=sign
while x!=0:
    dig=x%10
    rev=rev*10+dig
    x=x//10
rev*=sign
print(rev)