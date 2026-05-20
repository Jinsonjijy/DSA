"""i can implement it be a shrinking sliding window"""
l,size,s=0,float("inf"),0
for r in range(len(arr)):
    s+=arr[r]
    while s>=target:
        size=min(size,r-l+1)
        s-=arr[l]
        l+=1
return 0 if size==float("inf") else size