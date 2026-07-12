contacts = {}

# Add Contact
def add_contact():
    name = input("Enter Name: ")

    if name in contacts:
        print("Contact already exists!")
    else:
        phone = input("Enter Phone Number: ")
        contacts[name] = phone
        print("Contact added successfully!")

# Search Contact
def search_contact():
    name = input("Enter Name to Search: ")

    if name in contacts:
        print("Phone Number:", contacts[name])
    else:
        print("Contact not found!")

# Update Contact
def update_contact():
    name = input("Enter Name to Update: ")

    if name in contacts:
        phone = input("Enter New Phone Number: ")
        contacts[name] = phone
        print("Contact updated successfully!")
    else:
        print("Contact not found!")

# Delete Contact
def delete_contact():
    name = input("Enter Name to Delete: ")

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found!")

# View All Contacts
def view_contacts():
    if len(contacts) == 0:
        print("Contact Book is Empty!")
    else:
        print("\nContact List")
        for name, phone in contacts.items():
            print(name, ":", phone)

# Main Menu
while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. View All Contacts")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        update_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        view_contacts()
    elif choice == "6":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")
