""" this question is to find the smallest and the second smalles elemenet in the array"""
def secondsmallest(arr):
    smallest=arr[0]
    second_smallest=arr[0]
    for i in range(len(arr)):
        if smallest<arr[i]:
            second_smallest=smallest
            smallest=arr[i]

        if smallest<second_smallest<arr[i]:
            second_smallest=arr[i]
    return second_smallest
arr=[2,3,4,5,8]
print(secondsmallest(arr))
