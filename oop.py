class Vehicle:
    def __init__(self, max_speed, mileage):
        self.max_speed=max_speed
        self.mileage=mileage

Modelx=Vehicle(342, 90)
modely=Vehicle(134, 32)
modelZ=Vehicle(243, 56)

print("The mileage for model x is", Modelx.mileage)
print("The max speed for model x is", Modelx.max_speed)
print("The mileage for model y is", modely.mileage)
print("The max speed for model y is", modely.max_speed)
print("The mileage for model z is", modelZ.mileage)
print("The max speed for model z is", modelZ.max_speed)