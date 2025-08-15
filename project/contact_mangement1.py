# contact management system using class 

# Contact Book App Implementation

class ContactBook:
    def __init__(self):
        """
        Initialize the ContactBook class.
        The contacts are stored in a dictionary with the contact name as the key
        and a dictionary of phone and email as the value.
        """
        self.contacts = {}
    
    def create_contact(self, name, phone, email):
        """
        Create a new contact in the contact book.
        If the contact already exists, return an error message.
        :param name: Name of the contact
        :param phone: Phone number of the contact
        :param email: Email of the contact
        :return: Success or error message
        """
        if name in self.contacts:
            return f"Contact with name '{name}' already exists."
        self.contacts[name] = {'phone': phone, 'email': email}
        return f"Contact '{name}' created successfully."
    
    def view_contacts(self):
        """
        View all contacts in the contact book.
        If no contacts exist, return an appropriate message.
        :return: A formatted string of all contacts
        """
        if not self.contacts:
            return "No contacts available."
        # Format each contact's details as a string
        return "\n".join(
            [f"{name}: Phone: {details['phone']}, Email: {details['email']}"
             for name, details in self.contacts.items()]
        )
    
    def update_contact(self, name, phone=None, email=None):
        """
        Update an existing contact's details (phone and/or email).
        :param name: Name of the contact to update
        :param phone: New phone number (optional)
        :param email: New email (optional)
        :return: Success or error message
        """
        if name not in self.contacts:
            return f"Contact with name '{name}' not found."
        # Update only the provided details
        if phone:
            self.contacts[name]['phone'] = phone
        if email:
            self.contacts[name]['email'] = email
        return f"Contact '{name}' updated successfully."
    
    def delete_contact(self, name):
        """
        Delete a contact from the contact book.
        :param name: Name of the contact to delete
        :return: Success or error message
        """
        if name in self.contacts:
            del self.contacts[name]
            return f"Contact '{name}' deleted successfully."
        return f"Contact with name '{name}' not found."
    
    def search_contact(self, name):
        """
        Search for a contact by name.
        :param name: Name of the contact to search
        :return: Contact details or an error message
        """
        if name in self.contacts:
            details = self.contacts[name]
            return f"{name}: Phone: {details['phone']}, Email: {details['email']}"
        return f"Contact with name '{name}' not found."
    
    def count_contacts(self):
        """
        Count the total number of contacts in the contact book.
        :return: A message displaying the total count of contacts
        """
        return f"Total contacts: {len(self.contacts)}"


# Function to display the menu and get user input
def menu():
    """
    Display the main menu of the Contact Book app.
    :return: The user's menu choice as a string
    """
    print("\n--- Contact Book Menu ---")
    print("1. Create Contact")
    print("2. View All Contacts")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Search Contact")
    print("6. Count Contacts")
    print("7. Exit")
    choice = input("Choose an option (1-7): ")
    return choice


# Main function to run the Contact Book app
def run_contact_book():
    """
    Main function to manage the Contact Book app.
    Runs an interactive loop, allowing the user to choose options from the menu.
    """
    contact_book = ContactBook()  # Create an instance of ContactBook
    while True:
        choice = menu()
        if choice == '1':  # Create Contact
            name = input("Enter name: ")
            phone = input("Enter phone number: ")
            email = input("Enter email: ")
            print(contact_book.create_contact(name, phone, email))
        elif choice == '2':  # View All Contacts
            print("\nAll Contacts:")
            print(contact_book.view_contacts())
        elif choice == '3':  # Update Contact
            name = input("Enter name of the contact to update: ")
            phone = input("Enter new phone number (leave blank to skip): ")
            email = input("Enter new email (leave blank to skip): ")
            print(contact_book.update_contact(name, phone if phone else None, email if email else None))
        elif choice == '4':  # Delete Contact
            name = input("Enter name of the contact to delete: ")
            print(contact_book.delete_contact(name))
        elif choice == '5':  # Search Contact
            name = input("Enter name of the contact to search: ")
            print(contact_book.search_contact(name))
        elif choice == '6':  # Count Contacts
            print(contact_book.count_contacts())
        elif choice == '7':  # Exit
            print("Exiting Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


# Uncomment the following line to run the app:
# run_contact_book()



