arr=[1,3,45,5,8]
pref_arr=[0]*len(arr)
pref_arr[0]=arr[0]
for i in range(1,len(arr)):
    pref_arr[i]=pref_arr[i-1]+arr[i]
print(pref_arr)