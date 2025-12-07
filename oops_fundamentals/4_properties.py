# Access and Modifying Data:
# 2. Properties

class Person:
    def __init__(self,name,email,age):
        # Instance  attribute
        self.name = name
        self.__email = email
        self.age = age

    @property
    def email(self):
        print("email accessed")
        return self.__email
    
    @email.setter
    def set_email(self, new_email):
        if '@' in new_email:
            self.__email = new_email
        else:
            print("Invalid email")

user1 = Person("jon","jon@gmail.com",20)

print(user1.email)
user1.set_email="jondre@123.com"
print(user1.email)
    