# in this example twe creat the acccount management by using the oop cocept
# ****Bank Account Management System***

class Account(object):
    def __init__(self,account_holder,balance=0) -> None:
        self.balance=balance
        self.account_holder=account_holder

    def deposit(self):
        deposite_amount=int(input("enter the deposite amount:"))
        if deposite_amount>0 :
         self.balance+=deposite_amount
         return f"{self.account_holder} have total balace in your account is {self.balance}"

    def withdraw(self):
        withdraw_amount=int(input("enter the withdraw amount:"))
        if withdraw_amount>0 and self.balance>=withdraw_amount:
         self.balance-=withdraw_amount
         return f"{self.account_holder} you have total balance left in your account is {self.balance }"


class SavingAccount(Account):
    def __init__(self, account_holder,rate,balance=0) -> None:
        super().__init__(account_holder,balance)
        self.rate=rate
    def aplly_rate(self):
       self.balance+=(self.balance*self.rate)
       return f"interest rate per year is on total amount is  {self.balance}"
    
class CheckingAccount(Account):
   def __init__(self, account_holder, balance=0,withdrawal_limit=3) -> None:
      super().__init__(account_holder, balance)    
      self.withdrawal_limit=withdrawal_limit
      self.free_withdrawal=0
   def withdraw(self):
       if self.free_withdrawal<self.withdrawal_limit:
         self.free_withdrawal+=1
         return super().withdraw()
       else:
            print(f"{self.account_holder} you have reached maximun time of withdrawls")
       
# Account1=SavingAccount("rohan",0.8,100)       
# print(Account1.deposit())

# print(Account1.withdraw())
# print(Account1.aplly_rate())

savings_account = SavingAccount("Rohan", rate=0.05, balance=1000)  # Starting with 1000 balance
print(savings_account.deposit())  # Deposit money
print(savings_account.withdraw())  # Withdraw money
print(savings_account.aplly_rate())  # Apply interest rate

# Create a CheckingAccount and test withdrawals with limits
checking_account = CheckingAccount("Rohan", balance=500)  # Starting with 500 balance
print(checking_account.withdraw())  # First withdrawal
print(checking_account.withdraw())  # Second withdrawal
print(checking_account.withdraw())  # Third withdrawal
print(checking_account.withdraw()) 
