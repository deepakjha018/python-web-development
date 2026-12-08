#Single Inheritence

# class Animal:
#     def speak(self):
#         print("Animal speaks")

# class Dog(Animal):
#     def bark(self):
#         print("Dog barks")

# d = Dog()
# d.speak()
# d.bark()                



# Multiple Inheritance

# class Flyer:
#     def fly(self):
#         print("Flying")

# class Swimmer:
#     def swim(self):
#         print("Swimming")

# class Duck(Flyer, Swimmer):
#     pass


# d = Duck()
# d.fly()
# d.swim()

# MultiLevel Inheritence

class Animal:
    def speak(self):
        print("Animal can speak")

class Mammal(Animal):
    pass
class Cow(Mammal):
    pass


# Hierarchical Inheritance

class Animal:
    pass

class Dog(Animal):
    pass

class Cat(Animal):
    pass


# Hybrid Inheritance

