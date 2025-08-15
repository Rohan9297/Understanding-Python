
# here we  see how we access the all atributes in class and also how we change the object in the class 
class item:
    pay_rate=0.8 
    all=[]
    def __init__(self,name:str,price:float,quantity:int) :
        assert price>=1,f"price should be grater than zero"
        assert quantity>=1,f"quantity should be greater than zero"    

        self.name=name
        self.price=price
        self.quantity=quantity
        

        item.all.append(self)

    def calcualte_total__price(self):
        return f" : {self.price*self.quantity}"   
    def apply_discount(self):
        self.price=self.price*self.pay_rate
    def __repr__(self) -> str:
        return f"({self.name},{self.price},{self.quantity})"
item1=item("laptop",20000,3)
item4=item("phone",1000,3)
item3=item("keyboard",200,3)
item2=item("mouse",200,2)

print(item.all)
print(" name\tquantity\tprice")    
for names in item.all:
    print(f" {names.name}\t{names.quantity}\t{names.price}")