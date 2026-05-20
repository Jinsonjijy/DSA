

arr = [1,3,5,2,2]
pref_arr=[0]*len(arr)
pref_arr[0]=arr[0]
index=3
for i in range(1,len(arr)):
    pref_arr[i]=pref_arr[i-1]+arr[i]

sum1=pref_arr[index]-pref_arr[0]
for i in range(1,len(arr)):
    left_sum=pref_arr[i-1]
    right_sum=pref_arr[len(arr)-1]-pref_arr[i]
    if left_sum==right_sum:
        print(i)

