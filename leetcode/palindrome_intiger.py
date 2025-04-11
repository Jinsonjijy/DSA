class Solution:
    def isPalindrome(self,x):
        temp=x
        n=str(x)[::-1]
        return str(temp)==n
param_1=int(input("enter the number:"))
obj=Solution()
ret=obj.isPalindrome(param_1)
print("the value is "+str(ret))