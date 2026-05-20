arr=[1,1,1,1]

for i in range(len(arr)):
    if sum(arr[:i]) == sum(arr[i+1:]):
        print(i)
        break
else:
    print(-1)