""" Given an array of positive integers and a number k, find the length of the longest contiguous subarray whose sum is less than or equal to k."""
arr = [1,2,1,0,1,1,0]
k = 4
# we are using a two pointer approach
l=0
all_comb=[]
sum1=0
for r in range(len(arr)):
    sum1+=arr[r]
    if k>=sum1:
        all_comb.append(arr[l:r])
    elif k<sum1:
        sum1-=arr[l]
        l+=1
print(all_comb)