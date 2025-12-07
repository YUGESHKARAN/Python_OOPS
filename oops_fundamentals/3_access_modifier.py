# Access and Modifying Data:
# 1. Traditional way: make the data private and use getters and setters methods:

from datetime import datetime

# creating a Class Person
class Person:
    def __init__(self, name:str,email:str, age:int):

        #  # Instance attributes
        self.name = name      # public attribute
        self.__email = email  # private attribute (canno t be accessed outside the class)
        self._age = age        # protected attribute (but still it can be accessed outside of the class)

    # Getter method to access private attribute _
    def get_email(self):   
            print(f"Email accessed {datetime.now()}")
            return self.__email

    # Setter method to modify private attribute 
    def set_email(self, new_email):
            if "@" in new_email:
                self.__email = new_email
            else:
                print("Invalid email address")

          


user1  = Person("tom","tom@gamil.com", 20)

# accessing private attribute __email using getter method
print(user1.get_email())

# modifying private attribute __email using setter method
user1.set_email("tommy@123.com")

# accessing private attribute __email after modification
print(user1.get_email())