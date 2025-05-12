def  partition(a,low,high):
    pivot=a[high]
    i=low-1
    for j in range(low,high):
        if a[j]<=pivot:
            i=i+1
            a[i],a[j]=a[j],a[i]
    a[i+1],a[high]=a[high],a[i+1]
    return i+1
def quicksort(a,low=0,high=None):
    if high is None:

        high=len(a)-1
    if low<high:
        pivot_index=partition(a,low,high)
        quicksort(a,low,pivot_index-1)
        quicksort(a,pivot_index+1,high)
arr=[3,1,7,5,9,4,23,9,13,5]
quicksort(arr)
print(arr)