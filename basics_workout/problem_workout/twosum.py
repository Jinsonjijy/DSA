seen={}
for index,num in enumerate(nums):
    if b-num in seen:
        return [index,seen[b-num]]
    seen[num]=index

