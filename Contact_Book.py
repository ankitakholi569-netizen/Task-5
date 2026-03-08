contacts = []
#Task 5
def name():
    while True:
        name = input("Enter a Name: ")
        if name.isalpha():
            return name
        else:
            print("Invalid name! Please enter valid alphabetic characters.")

def phone():
    while True:
        phone = input("Enter a Phone number: ")
        if phone.isdigit():  
            return phone
        else:
            print("Invalid phone number! Please enter valid digits.")

def email():
    while True:
        email = input("Enter an Email: ")
        if "@" in email and "." in email.split("@")[-1]:
            return email
        else:
            print("Invalid email! Please enter a valid email address.")#(e.g., user@example.com)

def add_contact():
    name = name()
    phone = phone()
    email = email()
    address = input("Enter an Address: ")
    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }
    contacts.append(contact)
    print(" Your Contact added successfully!\n")

def view_contacts():
    if not contacts:
        print(" There is no contacts found.\n")
        return
    print("\n Contact List:")
    for i, c in enumerate(contacts, start=1):
        print(f"{i}. {c['name']} - {c['phone']}")
    print()

def search_contact():
    key = input("Enter name or phone to search: ")
    found = False
    for c in contacts:
        if key.lower() in c["name"].lower() or key in c["phone"]:
            print("\nFound Contact:")
            print(c)
            found = True
    if not found:
        print("Your Contact not found.\n")

def update_contact():
    name = input("Enter a name to update: ")
    for c in contacts:
        if c["name"].lower() == name.lower():
            c["phone"] = phone()
            c["email"] = email()
            c["address"] = input("New Address: ")
            print(" Your Contact is  updated!\n")
            return
    print("Contact not found.\n")

def delete_contact():
    name = input("Enter name to delete: ")
    for c in contacts:
        if c["name"].lower() == name.lower():
            contacts.remove(c)
            print(" Your Contact is deleted!\n")
            return
    print("Contact not found.\n")

while True:
    print("###** CONTACT BOOK MENU ** ###")
    print(" 1.You want to Add the  Contact,let's add this \n")
    print(" 2.You want to View the Contacts,here it is \n")
    print(" 3.You want to Search the Contact,let us search \n ")
    print(" 4.You want to Update the Contact,go for the updation \n")
    print(" 5.You want to  Delete the Contact,just do it \n")
    print(" 6. You want to Exit,So exit this \n")

    choice = input("Enter choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        update_contact()
    elif choice == "5":
        delete_contact()
    elif choice == "6":
        print("Exiting Contact Book !! Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.\n")