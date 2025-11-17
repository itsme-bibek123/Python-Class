# 1. Simple Function (No Input, No Output)

def greet():
    print("Hello, welcome to Python!")

greet()  # Hello, welcome to Python!


# 2. Function with Parameters

def greet(name):
    print(f"Hello, {name}!")

greet("Bibek")  # Hello, Bibek!

# 3. Function with Return Value
def add(a, b):
    return a + b

result = add(5, 3)
print(result)  # 8


# 4. Function with Default Parameters
def greet(name="Guest"):
    print(f"Hello, {name}!")

greet()         # Hello, Guest!
greet("Alice")  # Hello, Alice!


# 5. Function with Multiple Parameters
    
def multiply(a, b, c):
    return a * b * c

print(multiply(2, 3, 4))  # 24

# 6. Function with Arbitrary Number of Arguments (*args)

def sum_all(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(sum_all(1, 2, 3, 4))  # 10


# 7. Function with Keyword Arguments (**kwargs)
def student_info(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

student_info(name="Bibek", age=21, course="CS")

