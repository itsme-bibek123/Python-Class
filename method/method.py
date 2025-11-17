# Method in Python

# A method is also a function, but it belongs to an object.

# It is always called on some object (using .).

# Methods are defined inside a class.



# A class with a method
# class Car:
#     def car(self, brand, color):   
#         self.brand = brand
#         self.color = color

# # Create object
# My_car = Car()

# # Calling the method
# My_car.car("Tesla", "Black")   
# # car = My_car
# print(My_car.brand)
# print(car.color)




# A class with a method
class Calculator:
    def multiply(self, a, b):   # 'self' refers to the object
        return a * b

# Create object
calc = Calculator()

# Calling the method
print(calc.multiply(4, 5))   # 20



