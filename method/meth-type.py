#  1. Instance Method

# Most common type.

# Works with object’s data (self).

# Can access and modify object attributes.

class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def display_info(self):   # instance method
        print(f"Brand: {self.brand}, Color: {self.color}")

# Create object
my_car = Car("Tesla", "Red")
my_car.display_info()  # Brand: Tesla, Color: Red



# 2. Class Method

# Works with class variables (shared across all objects).

# Defined using @classmethod decorator.

# First parameter is cls (the class itself).


class Car:
    wheels = 4   # class variable

    @classmethod
    def show_wheels(cls):
        print(f"A car has {cls.wheels} wheels")

Car.show_wheels()  # A car has 4 wheels


# 3. Static Method

# Doesn’t use self or cls.

# Independent function inside a class.

# Defined using @staticmethod.


class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

print(Calculator.add(5, 3))  # 8

# 4. Special / Magic Methods
# Built-in methods with double underscores (__method__).

# Used to customize object behavior.


class Car:
    def __init__(self, brand):
        self.brand = brand

    def __str__(self):
        return f"Car brand is {self.brand}"

my_car = Car("BMW")
print(my_car)  # Car brand is BMW
