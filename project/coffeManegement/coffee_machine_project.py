# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time

# driver = webdriver.Chrome()  # Or specify path if needed
# driver.get('https://www.google.com')
# time.sleep(3)  # Keeps the browser open for 3 seconds so you can see it working
# username_field = driver.find_element(By.ID, 'rohan@123')  
# password_field = driver.find_element(By.ID, '0809')  
# submit_button = driver.find_element(By.ID, 'submit_button_id')

# driver.quit()  # Closes the browser

class coffeMachine(object):
    def __init__(self,water,milk,profit) -> None:
        self.water=water
        self.milk=milk
        self.profit=profit

    def show(self):
        # ingridients_list=[]
        # for i in self.water,self.milk,self.profit:
        #     ingridients_list.append(i)
        #     return ingridients_list
           return {
            "Water": self.water,
            "Milk": self.milk,
            "Profit": self.profit
        }

class Order(coffeMachine):
   def __init__(self, water, milk, profit) -> None:
       super().__init__(water, milk, profit)
       self.recipes={
        "latte":{"water":200,"milk":150,"price":70},
        "espresso":{"water":200,"milk":150,"price":70},
        "cappuccino":{"water":200,"milk":150,"price":70}
       }
   def placeOrder(self):
      
        coffeType=input("what whould you like to have? latte/espresso/cappucino: ").lower()
        if coffeType in self.recipes:
            recipe=self.recipes[coffeType]
            
            if self.water>=recipe["water"] and self.milk>=recipe["milk"]:
                self.water-=recipe["water"]
                self.milk-=recipe["milk"]
                self.profit+=recipe["price"]
                print(f"you selected the {coffeType}.... enjoy  cofee ☕")
            else:
                print("ohh....! sorry ,not enough ingridients ")    

        if coffeType=="report":
                print(self.show())
        else:
             print("thanks.....! \n have a great day ahead")

class Bill(Order):
    def __init__(self, water, milk, profit=0) -> None:
        super().__init__(water, milk, profit)
    def bill(self,cofeeType):
        # return self.placeOrder()
        if cofeeType in self.recipes:
            price=self.recipes[cofeeType]["price"]
            print(f"the price for {cofeeType} is ₹{price} ")


def main():
    machine=Bill(water=1000,milk=800,profit=0)

    while True:
        machine.placeOrder()
        another=input("would you like another coffee ? yes/ no").lower()
        if another !="yes":
            break
        print(machine.show())

if __name__=="__main__":
    main()        

        
        
    
    
        

            


            






