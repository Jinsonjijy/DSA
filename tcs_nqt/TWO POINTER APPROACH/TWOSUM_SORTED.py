arr=[1,2,3,5,6,9,14,15]
l,r=0,len(arr)-1
target=11
while l<=r:
    targ_sum=arr[l]+arr[r]
    if target==targ_sum:
        print(l,r)
        break
    elif targ_sum<target:
        l+=1
    else:
        r-=1


