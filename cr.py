class car:
    def __init__(self,topspeed,milage):
        self.topspeed = topspeed
        self.milage = milage

modelx = car(300,21)
modely = car(333,17)

print("modelx topspeed is", modelx.topspeed)
print("modelx millage is ", modelx.milage)

print("modely topspeed is", modely.topspeed)
print("modely millage is ", modely.milage)