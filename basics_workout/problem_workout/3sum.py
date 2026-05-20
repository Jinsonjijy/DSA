res=[]
nums=[]
nums.sort()
for i,a enumerate(nums):
    l,r=0,len(nums)-1
    if nums[i]==nums[i-1] and i>0:
        continue
    