sum1=sum(arr[:k])
max=sum1
for i in range(k,len(arr)):
    sum1+=-arr[i-k]+arr[i]
    max_sum=max(max,sum1)