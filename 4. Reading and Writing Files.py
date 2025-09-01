#Write a Python program to read the contents of a file and print them on the console.
file = open("myfile.txt", "r")
content = file.read()
print("File Contents:\n")
print(content)
file.close()

with open("myfile.txt", "r") as file:
    content = file.read()
    print("File Contents:\n")
    print(content)
