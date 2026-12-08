# class student:
#     def __init__(self, name):
#         self.name = name
#     def show(self):
#         print("Hi, ", self.name)

# s1 = student("Deepak")
# s1.show()    


# class Car:
#     def __init__(self,brand, color):
#         self.brand=brand
#         self.color = color

#     def describe(self):
#         print(self.color, self.brand)

# car1 = Car("Toyota","red")
# car2 = Car("Honda","blue")
# car1.describe()
# car2.describe()
# print(car1.brand)

# print(isinstance(car1,Car))
# to check if an object is instance of a class or not.


# create object "tarzan" of human class and display information using display_info() function.

# class Human:
#     def __init__(self, name, age, gender):
#         self.name = name
#         self.age = age
#         self.gender = gender

#     def display_info(self):
#         print(f"Name: {self.name}")
#         print(f"Age: {self.age}")    
#         print(f"Gender: {self.gender}")

# tarzan = Human("Tarzan", 18, "Male")
# tarzan.display_info()            


# tarzan.name = "Mogli"
# tarzan.age = 15
# tarzan.gender = "male"
# tarzan.display_info()

# Use hasattr() to check if attribute exist or not.

#Create a Car class with the properties - model, brand, fuel_type, and price. And also add two methods: one to display the car's 
# details and another to calculate the price after applying a discount.

class Car:
    def __init__(self, Model, Brand, Fuel_type, Price):
        self.Model = Model
        self.Brand = Brand
        self.Fuel_type = Fuel_type
        self.Price = Price

    def display_info(self):
        print(f"Car Model: {self.Model}")
        print(f"Car Brand: {self.Brand}")
        print(f"Car Fuel_type: {self.Fuel_type}")
        print(f"Car Price: {self.Price}")

    def discount(self):
        self.disc = self.Price * 10/100
        print(f"Car Price After Discount: {self.Price - self.disc}")

car1 = Car("Model S","Ferrari","Diesel",20000000 )

car1.display_info()
car1.discount()

        


