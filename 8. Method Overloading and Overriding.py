#Write Python programs to demonstrate method overloading and method overriding. 
class Calculator:
    # Method that behaves differently based on number of arguments
    def add(self, a=None, b=None, c=None):
        if a is not None and b is not None and c is not None:
            return a + b + c
        elif a is not None and b is not None:
            return a + b
        elif a is not None:
            return a
        else:
            return 0


# Using overloaded method
calc = Calculator()
print("Sum of 2 numbers:", calc.add(10, 20))         # Calls 2-arg version
print("Sum of 3 numbers:", calc.add(10, 20, 30))     # Calls 3-arg version
print("Single number:", calc.add(10))                # Single argument
print("No argument:", calc.add())                    # No argument

#2. Method Overriding in Python

class Animal:
    def sound(self):
        print("Animals make different sounds")

class Dog(Animal):
    # Overriding parent method
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    # Overriding parent method
    def sound(self):
        print("Cat meows")


# Demonstration of overriding
a = Animal()
d = Dog()
c = Cat()

a.sound()   # Calls parent class method
d.sound()   # Calls Dog's overridden method
c.sound()   # Calls Cat's overridden method


