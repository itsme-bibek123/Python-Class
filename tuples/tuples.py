    # A tuple of numbers
numbers = (10, 20, 30, 10)

print(numbers)        # (10, 20, 30, 10)
print(numbers[2])     # 30
# numbers.append(40)  ❌ Error: Tuples are immutable
print(numbers.count(10))  # 2
print(numbers.index(20))  # 1