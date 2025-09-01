#Write a Python program to write multiple strings into a file.
# Open a file in write mode
file = open("multilines.txt", "w")

# List of strings to write
lines = [
    "Python is powerful.\n",
    "File handling is simple in Python.\n",
    "This is the third line.\n"
]

# Write multiple strings to the file
file.writelines(lines)

# Close the file
file.close()

print("Multiple strings written to file successfully.")
