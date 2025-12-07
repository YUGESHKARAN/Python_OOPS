from bank_accounts import *

user1 = BankAccount("yugi",2000)
user2 = BankAccount("vir",200)
user3 = InterstRaiseAcc("jim",1000)
user4 = SavingsAccount('tom',100)

user1.deposit(50)
user1.withdraw(2000)
user1.transfer(50,user2)

user3.deposit(20)
user4.withdraw(10)
user4.transfer(20,user3)
user4.withdraw(10)

