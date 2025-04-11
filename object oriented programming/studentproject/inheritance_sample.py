# class baseclass:
#     def __init__(self):
#         print("this is base class Init")
# class subclass(baseclass):
#     def __init__(self):
#         baseclass.__init__(self)
#         print("this is subclass init")
#     def welcome(self):
#         print("welcome")
#     def display_name(self):
#         print("hello and welcome ")
# # x=baseclass()
# y=subclass()
#
# y.welcome()
# y.display_name()
#################OOPS CONCEPT ######################
class first:
    def display(self):
        print("hello this is the first class")
class second:
    def display(self):
        print("hello this is the second class")
class third(second,first):                                  #this is the multiple inheritance**********8**
    def welcome(self):
        print("hello this is third and welcome")

obj=third()
obj.display()