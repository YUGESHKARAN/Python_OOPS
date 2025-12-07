# Private methods

# methods that can only be accessible within the class
class BankAccount:
    
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance
 
    # Instance methid
    def deposit(self, amount):
        if self.__is_valid_amount(amount):  # Using Private method 1
            self.__balance += amount
            self.__log_transcation("deposit",amount) # Using Private method 2
        else:
            print("Enter valid amount")

    # Private method 1
    def __is_valid_amount(self, amount):
        return amount>0

    # Private method 2
    def __log_transcation(self,tracation_type,amount):
        print(f"Logging {tracation_type} amount: {amount} and {self.owner}'s current balance: {self.__balance}")
    
    

# Instace behaviour of BankAccount class
account1 = BankAccount("jon",300)
account1.deposit(200)

