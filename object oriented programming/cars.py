class car:
     def __init__(self,made,model,year,power):
         self.make = made
         self.model = model
         self.year = year
         self.power = power


     def driving(self):
         print(" car "+self.model+"\tis driving now ")
     def stop(self):
         print(" car\t"+self.model+"\tis stopped")
