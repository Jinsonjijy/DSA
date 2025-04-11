# class family:
#     year=2030
#     def __init__(self,name,age,place):
#         self.name=name
#         self.age=age
#         self.place=place
#     def display(self):
#         print("name\t"+self.name+"\nage\t"+str(self.age)+"\nplace\t"+self.place)
#     def add_age(self):
#         self.age=self.age+1
#
#     @classmethod
#     def add_year(cls):
#         cls.year=cls.year+1
#     @staticmethod
#     def welcoming():
#         print("hello welcome to this")
#
# x=family("johan",13,"krp")
# y=family("jinson",21,"toronto")
# x.display()
# y.display()
# fruits=["apple","orange","grpes","pineapple","mango","avacado"]
# newlist=[x for x in fruits if "a" in x]
# print(newlist)
fruits=["apple","orange","grpes","pineapple","mango","avacado"]
newlist=[x.upper() for x in fruits if "a" in x]
print(newlist)
secondlist=["hello" for x in fruits]
print(secondlist)
thirdlist=[x if x != "apple" else "orange" for x in fruits]
print(thirdlist)
fruits.sort(reverse=True)
print(fruits)