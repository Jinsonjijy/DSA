arr=[1,2,3,4,5]
target=7
hash_table=dict()
for i in range(len(arr)):
    if target-arr[i] in hash_table:
        print(i,hash_table[target-arr[i]])
    hash_table[arr[i]]=i