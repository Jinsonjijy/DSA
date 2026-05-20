list=[1,2,4,3,1,3]
a=set()
new=[]
for val in list:
    if val not in a:
        a.add(val)
    else:
        new.append(val)
if len(new)==0:
    print(f"it doesnot contain the duplicate elements ${val}",True)
else:
    print(f"it contain duplicate elements")