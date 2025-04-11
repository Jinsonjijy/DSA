class animal:
    alive=True
    def sleeping(self):
        print("this animal is sleeping now")
    def eating(self):
        print("this animal is eating now ")
class horse(animal):
    def running(self):
        print("this horse can walk and run")
class hawk(animal):
    def fly(self):
        print("this horse can fly and walk")
class fish(animal):
    def swimming(self):
        print("this fish is swimming now")

Horse=horse()
Hawk=hawk()
Fish=fish()
Horse.eating()
print(Horse.alive)
Fish.sleeping()
Fish.swimming()
