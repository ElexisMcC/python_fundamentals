"""
Program: Exception Handler

Description:
This program demonstrates exception handling by
validating numeric input and handling invalid list
indices. It provides user-friendly error messages
and allows users to retry after entering invalid data.
"""

# Handle invalid numeric input
while True:
    try:
        num = int(input("Enter a number: "))
        print(f"You typed {num}")
        break
    except ValueError:
        print("That wasn't a whole number! Please try again.")
        # Handle invalid list indices
fruits = ["apple", "banana", "orange"]

print("Available fruits:", fruits)

while True:
    try:
        index = int(input("Enter an index from 0 to 2: "))

        if index < 0:
            print("Please enter a non-negative index.")
            continue

        print("You selected:", fruits[index])
        break

    except ValueError:
        print("Please enter a whole number.")

    except IndexError:
        print("Index does not exist. Please enter 0, 1, or 2.")
