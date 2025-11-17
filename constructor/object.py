# What is an Object?

# An object is an instance of a class.

# A class is like a blueprint (design), and an object is the actual thing built from it.


class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

# Object creation
my_car = Car("Tesla", "Red")


# Here:

# Car = class (blueprint)

# my_car = object (real car)



# Why Do We Create Objects?

# To use OOP (Object-Oriented Programming)

# Objects let us organize code better.

# Instead of separate variables/functions, we group data + behavior together.


# Without object
car_brand = "Tesla"
car_color = "Red"

# With object
my_car = Car("Tesla", "Red")
print(my_car.brand)  # Tesla
