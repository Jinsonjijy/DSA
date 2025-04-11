arr=[2,1,3,4,5,6,56,-6] #implement an array or get it
small=arr[0] # assign first element as small
for i in range (len(arr)): #ittrate through the list/array
    if small>arr[i]: #compare the each element
        small=arr[i] # if it satisfy the condition
print(small) # at last print the small element

