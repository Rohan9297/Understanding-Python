# object oriented programing :-
class item:
    pay_rate=0.8 
    def __init__(self,name:str,price:float,quantity:int) :
        assert price>=1,f"price should be grater than zero"
        assert quantity>=1,f"quantity should be greater than zero"     
        self.name=name
        self.price=price
        self.quantity=quantity
        print(f"an instance of the {name}")
    def calcualte_total__price(self):
        return f"product of the function is : {self.price*self.quantity}"   
    def apply_discount(self):
        self.price=self.price*item.pay_rate
item1=item("laptop",10000,2)
item2=item("phone",3333,20)
print(item.__dict__)
print(item1.pay_rate)
print(item2.pay_rate)
# num1=int(input(""))
# num2=int(input(""))
# print(item1.calcualte_total__price(num1,num2))
# print(f"here is the instance of the first {item1.name}")
# print(f"here is the instance of the second {item2.name}")
# print(item1.quantity)



