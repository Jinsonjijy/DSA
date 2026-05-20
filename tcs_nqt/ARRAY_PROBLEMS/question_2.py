arr=[1,2,3,4,5,6,7]
d=5
num=0
if len(arr)==d:
    print(arr)
else :

    num=d%len(arr)
for i in range(num):
    data=arr.pop(0)
    arr.append(data)
print(arr)