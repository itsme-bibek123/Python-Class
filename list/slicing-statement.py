colors = [
    "Red",
    "Green",
    "Blue",
    "Yellow",
    "Orange",
    "Purple",
    "Pink",
    "Brown",
    "Black",
    "White",
    "Gray",
    "Cyan",
    "Magenta",
    "Lime",
    "Maroon",
    "Navy",
    "Olive",
    "Teal",
    "Silver",
    "Gold",
    "Beige",
    "Coral",
    "Turquoise",
    "Indigo",
    "Violet",
    "Lavender",
    "Salmon",
    "Crimson",
    "Chocolate",
    "Tan",
    "Khaki",
    "Plum",
    "Ivory",
    "Mint",
    "Peach",
    "Aqua",
    "SkyBlue",
    "SlateGray",
    "ForestGreen",
    "RoyalBlue",
    "HotPink",
    "DeepSkyBlue",
    "DarkRed",
    "DarkGreen",
    "DarkBlue",
    "LightGray",
    "LightGreen",
    "LightBlue",
    "LightPink",
    "LightYellow"
]
# simple Code 
# input_one = input("Enter start and end indices (comma-separated): ")
# start, end = map(int, input_one.split(","))
# print(colors[start:end]) 

# From function 


def slicing(start, end):
   
    return colors[start:end]

start_index = input("Enter start index: ")
start_index = int(start_index)
end_index = input("Enter end index: ")
end_index = int(end_index)
end_index = 7
sliced_colors = slicing(start_index, end_index)
print(sliced_colors)