class Parrot:
    species="bird"
    def __init__(self, name, age):
        self.name=name
        self.age=age
L8=Parrot("hi", 65)
Sicilian=Parrot("Hey", 66)

print("The species of L8 is ", L8.species)
print("The name of L8 is ", L8.name)
print("The age of L8 is", L8.age)
print("The species of Sicilian is ", Sicilian.species)
print("The name of Sicilian is ", Sicilian.name)
print("The age of Sicilian is", Sicilian.age)