# string are the sequence of characters used to represent text-based data in Python. They are immutable, meaning once a string is created, it cannot be modified. Strings can be created using single quotes (' '), double quotes (" "), or triple quotes (''' ''' or """ """) for multi-line strings.

sentence = 'today we are learning about strings in python'

print(sentence)

# Characteristics of strings:
# 1. Immutable: Strings cannot be changed after they are created.
# 2. Indexing: Each character in a string has an index, starting from 0 for the first character.
# 3. Slicing: You can extract a substring from a string using slicing.
# 4. Concatenation: You can combine strings using the + operator.

string = "Hello, Python!"
string = "hello, world!"

# print(string)

# Indexing

strings = [10,12,14,16,18,20]
# strings = "Python"
# 10 = 0
# 12 = 1
# 14 = 2
# 16 = 3
# 18 =4 
# 20 = 5


# print(strings[5])

# for string in strings:
#     print(string)

# slicing 
list  = [10, 20, 30, 40, 50, 60, 70]

# +ve indexing -> left to right
# start with 0 index

# -ve indexing -> Right to left
# start with -1

# [start:stop:steps]

print(list[0:7:2])  #From 0 Index to 3 index           Exclusive
print(list[:4])     #All elements of before index 4
print(list[3:])     #All elements after index 3
# print(list[::2])    
print(list[-3])     #get the index value from backward
print(list[::-1])   # To reverse the index value 



