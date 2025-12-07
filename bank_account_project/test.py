
class User:
    user_count = 0

    def __init__(self, name,age, gender):
        User.user_count += 1
        self.id = User.user_count
        self.name= name
        self.age = age
        self.gender = gender

    def __repr__(self):
        return f"User {self.id} {self.name}, gender: {self.gender}, age: {self.age} registered seccessfully"


users = []

print("==Welcome to user registeration poll==")
while True:
    print("Choose the options available below: ")
    print("\n1. To regiter")
    print("\n2. To display all the users")
    print("\n3. update user data")
    print("\n4. delete user data")
    print("\n5. To exit")

    choice = input("\nEnter your choice: ")

    if choice =='1':
        print("\nGive the following details: ")
        name = input("Enter the name: ")
        age = input("Enter the age: ")
        gender = input("Enter the gender: ")
        new_user = User(name,age,gender)
        users.append(new_user)

    elif choice =='2':
        if len(users)<1:
            print("\nNo users available")
        else:
            print("\n users details are: ")
            for user in users:
                print(user)
    elif choice =='3':
         print("enter the new users data")
         id  = int(input("enter your id"))
        
         for user in users:
             if user.id==id:
                 new_name = input("enter the new name: ")
                 new_age = input("enter the new age: ")
                 new_gender = input("enter the gender: ")

                 if new_name.strip()!="":
                     user.name = new_name
                 if new_age.strip()!="":
                    user.age = new_age
                 if new_gender.strip()!= "":
                     user.gender = new_gender

                 print("user update successfully")
                 break
             
    elif choice == '4':
         id = int(input("enter the id to delete account: "))     
         flag  = False
         for user in users:
             if user.id ==id:
                 flag = True
                 print(f"user {user.id} deleted successully") 
                 users.remove(user) 

                   
                  
             if not flag:
                print("user not found") 
            
                 
    elif choice == '5':
        print("Process terminated")
        break
    else:
        print("Invalid input")
    
         


        