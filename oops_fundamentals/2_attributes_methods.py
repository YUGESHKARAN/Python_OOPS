# creating a Class Person
class Person:
    def __init__(self, name:str, age:int):

        # class attributes (Instance attributes)
        self.name = name
        self.age = age

   # class method 
    def say_hello_method(self, person):
        print(f"sending message to {person.name}: Hi {person.name}, It's {self.name}")


# craeting objects from the class Person
user1 = Person("tom", 23)
user2 = Person("jim", 25)

# accessing method say_hello_method of the object user1 by passing object user2 as argument
user1.say_hello_method(user2)

# Accessing attribute name of the object user1
print(f"user1 name before modification: {user1.name}")

# Modifying attribute name of the object user1
user1.name = "harry"
print(f"user1 name after modification: {user1.name}")


