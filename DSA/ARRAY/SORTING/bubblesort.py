a=[24,14,25,35,1,16,12,27,0]
n=int(len(a))
print(n)
for i in range (n-1):
    for j in range (n-i-1):
        if a[j]>a[j+1]:
            a[j],a[j+1]=a[j+1],a[j]
print("sorted array"+str(a))
