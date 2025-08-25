# create_input.txt

with open("input.txt", "w") as file:
    file.write("Python is fun\n")
    file.write("File handling is useful\n")
    file.write("Practice makes perfect\n")
    
# Read from input.txt
with open("input.txt", "r") as file:
    content = file.read()

# Modify: convert to uppercase
modified_content = content.upper()

# Write to a new file
with open("output.txt", "w") as file:
    file.write(modified_content)

with open("output.txt", "r") as file:
    print(file.read())

