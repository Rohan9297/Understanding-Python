#  in this module we learn csv files, class method also we learn 
import csv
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
    
    # decorater :-change the behaviour of the function in quick way
    @classmethod
    def instantiate_from_csv(cls):
        with open('item.csv','r') as f:
            reader=csv.DictReader(f)
            items=list(reader)
        for item in items:
            print(item)    


    def __repr__(self) -> str:
        return f"({self.name},{self.price},{self.quantity})"
    
item.instantiate_from_csv()