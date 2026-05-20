arr=[-2,-3,5,4,1,-5,-6,]
curr_sum=0
max_sum=arr[0]
for i in range(len(arr)):
    curr_sum+=arr[i]
    max_sum=max(max_sum,curr_sum)
    # here we implemented the sum calc but now i wanted to
    if curr_sum<0:
        curr_sum=0
print(max_sum)
