class parrot:
    species = "bird"
    species2 = "dog"
    def __init__(self,name,age):
        self.name = name
        self.age = age

blu = parrot("blu", 10)
woo = parrot("woo",15)
sue = parrot("sue",2)


print("blu is a {}".format(blu.species))
print("woo is also a {}".format(woo.species))
print("sue is a {}".format(sue.species2))

print("{} is {} years old".format(blu.name,blu.age))
print("{} is {} years old".format(woo.name,woo.age))
print("{} is {} years old".format(sue.name,sue.age))
