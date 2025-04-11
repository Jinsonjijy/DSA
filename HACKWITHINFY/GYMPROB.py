e=int(input("enter the energy:"))
n=int(input("enter the number of exercise"))
a=[]
for i in range (n):
    x=int(input("enter the energy of each exercise :"+str(i+1)))

exercise_no=0
for i in range (n):
    for j in range(2):
        e-=a[i]
        exercise_no+=1
    if e<0:
        print("your energy is exhausted")
