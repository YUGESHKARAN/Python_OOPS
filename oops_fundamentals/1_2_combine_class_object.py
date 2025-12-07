# Creating class Dog 
class Dog:
    def __init__(self, name:str, breed:str, owner:str):
        # Instance attributes
        self.name=name
        self.breed = breed
        self.owner = owner
      
    def bark(self):
        print("Woof woof")
    
    def  owner_info(self):
        return f"owner name {self.owner.name}, address: {self.owner.address}, Mobile number: {self.owner.mobileNumber}"

# Creating Owner class
class Owner:
    def __init__(self, name:str, address:str, phoneNumber:str):
        self.name = name
        self.address = address
        self.mobileNumber = phoneNumber


# Creating object of Dog class

owner1 = Owner("rahul", "bangalore", "111 2222")

dog1 = Dog("puppy","country breed", owner1)

print(dog1.owner_info())