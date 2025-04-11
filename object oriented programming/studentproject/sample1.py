from studentclass import student
name=input("enter the name")
age=input("enter the age")
mark1=int(input("enter mark1"))
mark2=int(input("enter the mark2"))
mark3=int(input("enter the mark3"))
stud1=student(name,age,mark1,mark2,mark3)
stud1.printing()
stud1.calc()