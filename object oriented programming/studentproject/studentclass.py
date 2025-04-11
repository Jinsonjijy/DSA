class student:
    def __init__(self,name,age,mark1,mark2,mark3):
        self.name=name
        self.age=age
        self.mark1=mark1
        self.mark2=mark2
        self.mark3=mark3
    def printing(self):
        print("name:"+self.name+"\nage"+self.age+"mark of 3 sub"+str(self.mark1)+str(self.mark2)+str(self.mark3))
    def calc(self):
        avg1=int((self.mark1+self.mark3+self.mark2)/3)
        print("average mark:"+str(avg1))
