# class dog:
#     name="gimmy"
#     def printing(self):
#         print(self.name)
#
#     pass
# obj=dog()
# obj.name="rocky"
# obj.printing()

from cars import car
car_1=car("chevy","camero",1982,700)
car_2=car("nissan","patrol",1999,650)
print(car_1.model)
print(car_2.model)
car_1.driving()
car_2.stop()


