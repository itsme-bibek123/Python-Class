# A dictionary with student details
student = {
    "name": "Alice",
    "age": 21,
    "course": "Computer Science"
}

print(student)            # {'name': 'Alice', 'age': 21, 'course': 'Computer Science'}
print(student["name"])    # Alice
student["age"] = 22       # update value
student["city"] = "NY"    # add new key-value


print(student)
print(student.get("course"))  # Computer Science
print(student.keys())         # dict_keys(['name', 'age', 'course', 'city'])
print(student.values())       # dict_values(['Alice', 22, 'Computer Science', 'NY'])
print(student.items())        # dict_items([('name', 'Alice'), ('age', 22), ('course', 'Computer Science'), ('city', 'NY')])
student.pop("city")      # remove key-value
print(student)
student.clear()          # clear all items
print(student)           # {}

""""
dict is a mutable data type in python which is used to store multiple items in a single variable.
Dictionaries are created using curly braces {} and items are stored as key-value pairs.
Dictionaries can contain items of different data types, including other dictionaries.       
"""