 #Write a Python program to create a class and access its properties using an object.
# Define a class
class Person:
    # Constructor to initialize properties
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Create an object of the class
person1 = Person("Aman", 22)

# Access properties using the object
print("Name:", person1.name)
print("Age:", person1.age)
