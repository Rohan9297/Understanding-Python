class Store:
    def __init__(self):
        # Dictionary to store product details with product code as the key
        # Each product has a name and a price
        self.products = {
            'P001': {'name': 'Apple', 'price': 0.5},
            'P002': {'name': 'Banana', 'price': 0.3},
            'P003': {'name': 'Milk', 'price': 1.2},
            'P004': {'name': 'Bread', 'price': 1.0},
            'P005': {'name': 'Eggs', 'price': 2.5}
        }

    def display_products(self):
        # Display available products
        print("Available Products:")
        print("Code\tName\tPrice")
        for code, details in self.products.items():
            print(f"{code}\t{details['name']}\t${details['price']:.2f}")

    def generate_bill(self, quantities):
        # Calculate total cost and print itemized bill
        total = 0
        print("\n--- Bill ---")
        print("Code\tName\tQty\tPrice\tTotal")
        for code, qty in quantities.items():
            if code in self.products:
                name = self.products[code]['name']
                price = self.products[code]['price']
                item_total = price * qty
                total += item_total
                print(f"{code}\t{name}\t{qty}\t${price:.2f}\t${item_total:.2f}")
        print(f"\nTotal Amount: ${total:.2f}")

def main():
    store = Store()
    store.display_products()

    # Ask the user for quantities of each product
    quantities = {}
    print("\nEnter the quantity for each product (or 0 to skip):")
    for code in store.products:
        try:
            qty = int(input(f"Quantity of {store.products[code]['name']} ({code}): "))
            if qty > 0:
                quantities[code] = qty
        except ValueError:
            print("Please enter a valid integer quantity.")

    # Generate and display the bill
    store.generate_bill(quantities)

if __name__ == "__main__":
    main()

