#Write Python programs to demonstrate different types of inheritance (single, multiple, 
#multilevel, etc.).

# Single Inheritance Example
class Animal:
    def speak(self):
        print("Animals can make sounds")

class Dog(Animal):  # Dog inherits from Animal
    def bark(self):
        print("Dog barks: Woof Woof")

# Create object
d = Dog()
d.speak()   # Inherited from Animal
d.bark()    # Defined in Dog


# Multilevel Inheritance Example
class LivingBeing:
    def breathe(self):
        print("All living beings breathe")

class Animal(LivingBeing):  # Animal inherits from LivingBeing
    def eat(self):
        print("Animals eat food")

class Dog(Animal):  # Dog inherits from Animal
    def bark(self):
        print("Dog barks: Woof Woof")

# Create object
d = Dog()
d.breathe()  # From LivingBeing
d.eat()      # From Animal
d.bark()     # From Dog


# Multiple Inheritance Example
class Father:
    def skills(self):
        print("Father: Knows driving")

class Mother:
    def skills(self):
        print("Mother: Knows cooking")

class Child(Father, Mother):  # Inherits from both
    def skills(self):
        super().skills()  # Calls first parent as per MRO
        print("Child: Knows coding")

# Create object
c = Child()
c.skills()


# Hierarchical Inheritance Example
class Vehicle:
    def fuel(self):
        print("Vehicles need fuel")

class Car(Vehicle):
    def wheels(self):
        print("Car has 4 wheels")

class Bike(Vehicle):
    def wheels(self):
        print("Bike has 2 wheels")

# Create objects
c = Car()
b = Bike()
c.fuel()
c.wheels()
b.fuel()
b.wheels()


# Hybrid Inheritance Example
class A:
    def methodA(self):
        print("This is class A")

class B(A):
    def methodB(self):
        print("This is class B")

class C(A):
    def methodC(self):
        print("This is class C")

class D(B, C):  # Hybrid (inherits from both B and C)
    def methodD(self):
        print("This is class D")

# Create object
d = D()
d.methodA()  # From A
d.methodB()  # From B
d.methodC()  # From C
d.methodD()  # From D
