# here we explore the class attribute vs instance attribute 

class BankAccount(object):
    intersest_rate=3.5
    def __init__(self,account_number,balance) -> None:
        self.account_number=account_number
        self.balance=balance

    def show(self):
        return f"user account number is {self.account_number} and the  total balance is {self.balance} "


user1=BankAccount(2333,3333)        
user2=BankAccount(222,124578)        
user3=BankAccount(1234,895623)        
user4=BankAccount(458,25638)        

print(user1.balance)
print(user1.account_number)
print(user1.intersest_rate)

# here we override  the class atribute 
BankAccount.intersest_rate=4.6
print(user2.balance)
print(user2.account_number)
print(user2.intersest_rate)


# magic method:

class Rectangle():
    def __init__(self,length,breadth) -> None:
        self.length=length
        self.breadth=breadth
    def __str__(self) -> str:
        return f" rectangle: {self.length}x{self.breadth}"

    def __eq__(self, other) -> bool:
            return self.length*self.breadth==other.length*other.breadth

    

rec1=Rectangle(2,4)            
rec2=Rectangle(34,56)

print(rec1)
print(rec1==rec2)