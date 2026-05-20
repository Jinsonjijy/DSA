list=[1,19,100,3,4,5,70,6,7]
largest=list[0]
second=0
for i in range(1,len(list)):
    if list[i]>=largest:
        second=largest
        largest=list[i]
    elif second<=list[i]<=largest:
        second=list[i]
print(second)
print(largest)


