class Solution(object):
    def romanToInt(self,s):

        if 1<=len(s)<=15 and ('I','V','X','L','C','D','M') in s:
            print(s)

obj=Solution
obj.romanToInt(input("enter the roman number:"))