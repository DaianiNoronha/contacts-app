from contacts.menu import show_menu
from contacts import add_contact, list_contacts, edit_contact, delete_contact
from contacts.favorites import mark_favorite, unmark_favorite, list_favorites


# Initialize an empty list to store contacts
contacts_list = []

while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == '1':
        print("\nAdd a New Contact")
        name = input("Enter name: ")
        email = input("Enter email: ")
        phone = input("Enter phone: ")
        add_contact(contacts_list, name, email, phone)

    elif choice == '2':
        list_contacts(contacts_list)

    elif choice == '3':
        list_contacts(contacts_list)
        user_index = int(input("\nEnter contact index to edit: "))
        edit_contact(contacts_list, user_index)

    elif choice == '4':
        list_contacts(contacts_list)
        user_index = int(input("\nEnter contact index to mark as favorite: "))
        mark_favorite(contacts_list, user_index)

    elif choice == '5':
        list_contacts(contacts_list)
        user_index = int(input("\nEnter contact index to unmark as favorite: "))
        unmark_favorite(contacts_list, user_index)

    elif choice == '6':
        list_favorites(contacts_list)

    elif choice == '7':
        list_contacts(contacts_list)
        user_index = int(input("\nEnter contact index to delete: "))
        delete_contact(contacts_list, user_index)

    elif choice == '8':
        print("Exiting the program.")
        break

    else:
        print("Invalid choice. Please try again.")