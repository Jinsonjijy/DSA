str1="apple"
str2="hello"
ap="abcdefghijklmnopqrstuvwxyz"
res=""
for i in range(len(str1)):
    index=(ap.index(str1[i])+ap.index(str2[i])+1)%26
    res+=ap[index]
print(res)
print(res[::-1])