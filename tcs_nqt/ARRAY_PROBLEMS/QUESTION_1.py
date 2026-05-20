res=None
arr=[-1,-1,0,0,2]
for i in range(len(arr)):
    if arr[i] in arr[i+1:] or arr[i] in arr[:i]:
        continue
    else:
        res=arr[i]
        break
if res == None:
    print(None)
else:
    print(res)