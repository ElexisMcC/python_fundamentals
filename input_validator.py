"""
Program: Input Validator

Description:
This program validates integer, float, and string
inputs. It repeatedly prompts the user until valid
input is received. It also removes unnecessary
whitespace and enforces string length requirements.
"""

while True:
    try:
        age = int(input("Enter your age: "))
        break
    except ValueError:
        print("Invalid input. Please enter a whole number.")

print("Your age is:", age)
while True:
    try:
        price = float(input("Enter the price: "))
        break
    except ValueError:
        print("Invalid input. Please enter a number.")

print("The price is:", price)
while True:
    name = input("Enter your name: ").strip()

    if 2 <= len(name) <= 50:
        break
    else:
        print("Name must contain 2 to 50 characters.")

print("Your name is:", name)
