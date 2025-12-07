# Banking Application

class BankAccount:
    def __init__(self, account_name, initial_amount):
        self.name = account_name
        self._balance = initial_amount
        print(f"'{self.name}' account created with balance ${self._balance}")
    
   
    def get_balance(self):
        print(f"{self.name}'s current balance is ${self._balance}")

    def deposit(self, amount):
        try:
            self._is_valid_amount(amount)
            self._balance += amount
            print("\namount deposited successfully:")
            self.get_balance()
        except Exception as error:
           print(error)
    

    def withdraw(self,amount):
          try:
              self._is_viable_transcation(amount)
              self._balance -= amount
              print(f"\namount ${amount} Withdrawed successfully")
              self.get_balance()

          except Exception as error:
              print(error) 


    def transfer(self,amount, account):
        try:
            self._is_valid_amount(amount)
            self._is_viable_transcation(amount)
            self.withdraw(amount)
            account.deposit(amount)
            print(f"\nBeginning transcation: \n${amount} transferred from {self.name}'s to {account.name}'s account")
        except Exception as error:
            print(error) 
        
    def _is_viable_transcation(self,amount):
        if self._balance >= amount:
            return
        else:
            raise Exception(f"\nTranscation interrupted: \n{self.name} only has the balance ${self._balance}")

    def _is_valid_amount(self, amount):
        if amount >= 0:
            return
        else:
            raise Exception("Invalid amount")
        
         
class InterstRaiseAcc(BankAccount):
    def deposit(self, amount):
        try:
            self._is_valid_amount(amount)
            self._balance = self._balance + (amount*1.05)
            self.get_balance()
        except Exception as error:
            print(error)

class SavingsAccount(InterstRaiseAcc):
    def __init__(self, name, amount):
        super().__init__(name,amount)
        self.fee = 5

    def withdraw(self, amt):
        try:
            self._is_valid_amount(amt + self.fee)
            self._is_viable_transcation(amt +  self.fee)
            self._balance -= amt + self.fee
            self.get_balance()
        except Exception as error:
            print(error)

        
        