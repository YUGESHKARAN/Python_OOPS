# Encapsulation

# funamental principles of OOP, used to bundeling the data, attributes or methods.
# It allows controlled way of accessing and modifying data, rather than direct access.
class BankAccount:

    def __init__(self):
        self.__balance = 0.0

    @property
    def balance(self):
        return self.__balance

    def deposite(self, amount):
        if amount <=0 :
            raise ValueError("Deposite amount must be positive value")
        self.__balance += amount
        print(f"{amount} deposited and current balance: {self.__balance}")
    
    def withdraw(self,amount):
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive value")
        
        if amount > self.__balance:
            raise ValueError("Insufficient balance")
        
        print(f"{amount} withdraw and current balance: {self.__balance - amount}")
        self.__balance -= amount
    
      
# balance attribute is encapsulated, modification logics are proteced witin the class.


account = BankAccount()
print(account.balance)
account.deposite(10)
print(account.balance)
account.withdraw(2)
print(account.balance)