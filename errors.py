# Ask user for filename
filename = input("Enter the filename: ")

try:
    with open(filename, "r") as file:
        print(file.read())
except FileNotFoundError:
    print(" Error: The file does not exist.")
except PermissionError:
    print("Error: You don’t have permission to read this file.")
