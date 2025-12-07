# Static attributes 

# static attributes (sometimes called as class attributes) which belongs to the class itself, not to a specific instance 

class User:
    # Static attribute values are shared among the class
    user_count = 0

    def __init__(self, name, email):
        # Instance attribute - contains unique values for diff objects
        self.name = name
        self.email = email
        User.user_count += 1
    
    def display_user(self):
        return f"User name: {self.name}, Email: {self.email}"
    
user1 = User("jon","jon@123.com")  
user2 = User("lin","lin@gmail.com") 

print(User.user_count)
print(user1.user_count)
print(user2.user_count)