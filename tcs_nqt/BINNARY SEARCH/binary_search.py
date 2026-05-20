arr = [1,2,2,2,3,4]
target = 2
""" int his we need """
l=0
r=len(arr)-1
while l<=r:
    mid=(l+r)//2
    if arr[mid]==target and arr[mid+1]!=target:
        print(mid)
        break

    elif target>=arr[mid]:
        l=mid+1
    else:
        r=mid-1