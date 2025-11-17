# A list of fruits
fruits = ["apple", "banana", "mango", "apple"]

print(fruits)         # ['apple', 'banana', 'mango', 'apple']
print(fruits[1])      # banana
fruits.append("orange")
print(fruits)         # ['apple', 'banana', 'mango', 'apple', 'orange']
print(fruits.count("apple"))  # 2
print(fruits.index("mango"))  # 2
print(fruits.pop(2))   # orange
print(fruits)         # ['apple', 'banana', 'mango', 'apple']
print(fruits.sort())  # None (sort() modifies the list in place and returns None
print(fruits)         # ['apple', 'apple', 'banana', 'mango']
print(fruits.reverse()) # None (reverse() modifies the list in place and returns None)
print(fruits)         # ['mango', 'banana', 'apple', 'apple']    print(num_1 / num_2)
print(len(fruits))    # 4       

""""
list is a mutable data type in python which is used to store multiple items in a single variable.
Lists are created using square brackets [] and items are separated by commas.
Lists can contain items of different data types, including other lists.
Lists are ordered, meaning that the items have a defined order and can be accessed using their index.
Lists are mutable, meaning that their items can be changed, added, or removed after the list has been created.
"""