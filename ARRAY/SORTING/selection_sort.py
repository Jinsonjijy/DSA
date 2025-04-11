my_arr=[7,9,12,11,3]
n=len(my_arr)
print(n)
for i in range (n-1):
    min_index=i
    for j in range (i+1,n):
        if my_arr[j] < my_arr[min_index]:
            min_index=j
            min_val=my_arr.pop(min_index)
            my_arr.insert(i,min_val)
print(my_arr)
x=6
x=7
print(x)