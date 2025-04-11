from pdb import post_mortem


class person(object):
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def details(self):
        print("name:"+self.name+"\nage"+str(self.age))
class employee(person):
    def __init__(self,name,age,salary,post):
        self.salary=salary
        self.post=post
        person.__init__(self,name,age)
    def display(self):
        print("salary:"+str(self.salary)+"\npost"+self.post)
n=int(input("enter the number of employee"))
obj=[]
for i in range(0,n):
    print("enter the details of employee"+str(i+1))
    name=input("enter the name:")
    age=int(input("enter the age:"))
    salary=float(input("enter the salary:"))
    post=input("enter the designation of the employee:")
    obj.append(employee(name,age,salary,post))
for i in range(0,n):
    res=obj[i]
    res.details()
    res.display()



