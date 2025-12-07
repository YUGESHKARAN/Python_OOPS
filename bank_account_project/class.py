class User:
    def __init__(self,name,age,gender):
        self.name = name
        self.age = age
        self.gender = gender
    
    def __repr__(self):
        return f"name: {self.name} age:{self.age} gender:{self.gender}"

user1 = User("yugi",23,'M')

print(user1)

