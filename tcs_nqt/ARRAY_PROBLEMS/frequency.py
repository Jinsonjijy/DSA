from traceback import print_exc

list =[19,10,10,20,30,19,20,20]
freq={}
for val in list:
    if val in freq:
        freq[val]+=1
    else:
        freq[val]=1
frequent=0
larger=0
for x in freq:
    if freq[x]>larger:
        frequent=x
        larger=freq[x]

print(freq)
print(frequent)