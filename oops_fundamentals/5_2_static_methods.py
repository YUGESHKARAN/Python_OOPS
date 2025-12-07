# Static methods

# methods that belongs to class itself, rather than to a specific instance of the class

class BankAccount:
    MIN_BALANCE =100

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance
 
    # Instance methid
    def deposite(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"{self.owner}'s current balance: {self.__balance}")
    

    # Static method
    @staticmethod
    def is_valid_interest_rate(rate):
        return  0 <= rate <=5
    

# Instace behaviour of BankAccount class
account1 = BankAccount("jon",300)
account1.deposite(200)


# Static behaviour of BankAccount class
print(BankAccount.is_valid_interest_rate(21))