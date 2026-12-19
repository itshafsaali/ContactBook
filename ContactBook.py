import json

FILE_NAME="contact_book.json"

def validate_contacts(data):
    valid_contacts = {}
    for name, phone_number in data.items():
        if isinstance(name, str) and name.strip() and isinstance(phone_number, str) and phone_number.strip():
            name=name.strip().lower()
            phone_number=phone_number.strip()
            if name not in valid_contacts:
                valid_contacts[name]=phone_number
    return valid_contacts

def load_contacts():
    try:
        with open(FILE_NAME,"r",encoding="utf-8") as file:
            data=json.load(file)
            if isinstance(data, dict):
                return validate_contacts(data)
            else:
                print("Invalid Json data")
                return{}
    except FileNotFoundError:
        print("File does not exist")
        return {}
    except OSError:
        print("Unable to access the contacts file")
        return {}
    except json.JSONDecodeError:
        print("Invalid Json Data")
        return {}

def save_contacts(contacts):
    try:
        with open(FILE_NAME,"w",encoding="utf-8") as file:
            json.dump(contacts,file,indent=4)
    except OSError:
        return False
    else:
        return True

def add_contact(contacts):
    name=input("Enter contact name: ").strip()
    name=name.lower()
    if not name:
        print("Name cannot be empty")
    elif name in contacts:
        print("Contact already exists")
    else:
        phone_number=input("Enter phone number: ").strip()
        if not phone_number:
            print("Phone number cannot be empty")
        else:
            contacts[name]=phone_number
            result=save_contacts(contacts)
            if not result:
                del contacts[name]
                print("Contact could not be added because saving failed")
            else:
                print("Contact added and saved successfully")

def display_contacts(contacts):
    if not contacts:
        print("No contacts found")
    else:
        for name,phone_number in contacts.items():
            print(name,":",phone_number)

def search_contact(contacts,name):
    name=name.strip().lower()
    if name in contacts:
        print(name,":",contacts[name])
    else:
        print("Contact not found")

def update_contact(contacts,name):
    name=name.strip().lower()
    if name in contacts:
        old_phone_number=contacts[name]
        new_phone_number=input("Enter new phone number: ").strip()
        if not new_phone_number:
            print("Phone number cannot be empty")
        else:
            contacts[name]=new_phone_number
            result=save_contacts(contacts)
            if not result:
                contacts[name]=old_phone_number
                print("Contact could not be updated because saving failed")
            else:
                print("Contact updated and saved successfully")
    else:
        print("Contact not found")

def delete_contact(contacts,name):
    name=name.strip().lower()
    if name in contacts:
        phone_number = contacts[name]
        del contacts[name]
        result=save_contacts(contacts)
        if not result:
            contacts[name]=phone_number
            print("Contact could not be deleted because saving failed")
        else:
            print("Contact deleted and saved successfully")
    else:
        print("Contact not found")

def main():
    contacts = load_contacts()

    choice=0
    while choice!=6:
        print("\n===== CONTACT BOOK =====\n")
        print("1. Add Contact")
        print("2. Display Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        try:
            choice=int(input("Enter choice: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if choice==1:
            add_contact(contacts)
        elif choice==2:
            display_contacts(contacts)
        elif choice==3:
            name=input("Enter name: ")
            search_contact(contacts,name)
        elif choice==4:
            name=input("Enter name: ")
            update_contact(contacts,name)
        elif choice==5:
            name=input("Enter name: ")
            delete_contact(contacts,name)
        elif choice==6:
            print("Program terminated")
        else:
            print("Invalid choice")

if __name__=="__main__":
    main()