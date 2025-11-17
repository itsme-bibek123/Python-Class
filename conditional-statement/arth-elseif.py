number_1 = int(input("Write the number 1 value: "))
number_2 = int(input("Write the number 2 value: "))

choice = input("Write you choice +, - , *, /: ")

if choice == '+':
    print(f'The addition of {number_1} and {number_2} is {number_1 + number_2}' )
elif choice == '-':
    print(f'The subtraction of {number_1} and {number_2} is {number_1 - number_2}' )

elif choice == '*':
    print(f'The multiply of {number_1} and {number_2} is {number_1 * number_2}' )

elif choice == "/":
    print(f'The division of {number_1} and {number_2} is {number_1 / number_2}' )