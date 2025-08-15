# Write a python program that has a class store which keeps a record of 
# code and prices of each product. Display a menu of all products to the 
# user and prompt him/her to enter the quantity of each item required. 
# Generate a bill and display the total amount  
class store:
    def __init__(self,) -> None:
        self.products = {
            'P001': {'name': 'Apple', 'price': 0.5},
            'P002': {'name': 'Banana', 'price': 0.3},
            'P003': {'name': 'Milk', 'price': 1.2},
            'P004': {'name': 'Bread', 'price': 1.0},
            'P005': {'name': 'Eggs', 'price': 2.5}
            }
    def dispaly_product(self):
        for code,info in self.products.items():
            print("available products are as :")
            print("code\tName\tprice")
            print(f"{code}:\t{info['name']}\t{info['price']:.2f}")
    def generate_bill(self,quantities):
        total=0
        print("******bill******")
        print("code\tName\tqty\tprice\tTotal")
        for code,qty in quantities.items():
            if code in self.products:
                name = self.products[code]['name']
                price = self.products[code]['price']
                item_total=price*qty
                total=total+item_total
                print(f"{code}:\t {name} \t {price} \t {item_total: 2f}")
        print(f"total amount is {total :2f}")


def main():
    store_items=store()
    store_items.dispaly_product()


    quantities={}
    print("\nenter the quantity of each product")
    for code in store.products:
        try:
            qty=int(input(f"quantity of {store.products['code']['name']}({code})"))
            if qty>0:
                quantities[code]=qty

        except ValueError:
            print("please enter the valid integer quantity:")

    store.generate_bill(quantities)
if __name__=="__main__":
    main()