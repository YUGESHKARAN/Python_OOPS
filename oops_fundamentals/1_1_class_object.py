# Creating class Dog 
class Dog:
    def __init__(self, name, breed ):
        # Instance attributes
        self.name=name
        self.breed = breed
      
    def bark(self):
        print("Woof woof")


# creating objects of class Dog
dog1 = Dog("puppy","Labrador")
dog2 = Dog("gimmy","country breed")

print("object 1 details:")
dog1.bark()
print(dog1.name)
print(dog1.breed)

print("\n")

print("object 2 details:")
dog2.bark()
print(dog2.name)
print(dog2.breed)

