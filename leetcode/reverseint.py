def reversing(x):
            if x<0:
                res=0
                while x!=0 :
                    r=x%10
                    res=res*10+r
                    x=x//10
                return int("-"+(str(res)))
            elif x>0:
                res=0
                while x!=0 :
                    r=x%10
                    res=res*10+r
                    x=x//10
                return res
            else:
                return 0
v=reversing(int(input("enter the number")))
print(v)