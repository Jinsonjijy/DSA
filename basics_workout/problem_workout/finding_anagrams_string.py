from collections import Counter
st="abcabdcbad"
p="abc"
res=[]
window_p=Counter(p)
window_s=Counter(st[:len(p)])
if window_p==window_s:
    res.append(0)
for i in range(len(p),len(st)):
    window_s[st[i]]+=1
    left_char=st[i-len(p)]
    if window_s[left_char]==1:
        del window_s[left_char]
    else:
        window_s[left_char]-=1
    if window_s==window_p:
        res.append(i-len(p)+1)
print(res)