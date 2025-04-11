from DSA.ARRAY.SORTING.selection_sort import my_arr

myarr=[3,7,5,11,1,2,8]
n=len(myarr)
print(n)
for i in range (1,n):
    index_val=i
    current_value=myarr[i]
    for j in range (i-1,-1,-1):#it is  a reverse loop
        if my_arr[j]>current_value:
            index_val=j
            myarr.insert(index_val,current_value)
print(myarr)
