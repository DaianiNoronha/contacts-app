# Define the Contact class
class Contact:
    def __init__(self, name, email, phone):
        self.name = name
        self.email = email
        self.phone = phone
        self.is_favorite = False

    def mark_favorite(self):
        self.is_favorite = True

    def unmark_favorite(self):
        self.is_favorite = False

# Function to add a new contact
def add_contact(contacts_list, name, email, phone):
    new_contact = Contact(name, email, phone)
    contacts_list.append(new_contact)
    print(f"Contact {name} added successfully.")
    return

# Function to list all contacts
def list_contacts(contacts_list):
    print("\nContacts List:")
    if not contacts_list:
        print("No contacts available.")
        return
    for i, contact in enumerate(contacts_list, start=1):
        fav_status = " (Favorite)" if contact.is_favorite else ""
        print(f"{i}. Name: {contact.name} - Email: {contact.email} - Phone: {contact.phone}{fav_status}")
    return

# Function to edit an existing contact
def edit_contact(contacts_list, user_index):
    """Edit a contact by its index (user sees 1-based indexing)."""
    
    if 1 <= user_index <= len(contacts_list):
        contact = contacts_list[user_index - 1]

        name = input("Enter new name (leave blank to keep current): ")
        email = input("Enter new email (leave blank to keep current): ")
        phone = input("Enter new phone (leave blank to keep current): ")

        if name:
            contact.name = name
        if email:
            contact.email = email
        if phone:
            contact.phone = phone

        print(f"Contact {user_index} updated successfully.")
    else:
        print("Invalid contact index. No contact was updated.")
    return

def delete_contact(contacts_list, user_index):
    if 1 <= user_index <= len(contacts_list):
        removed_contact = contacts_list.pop(user_index - 1)
        print(f"Contact {removed_contact.name} deleted successfully.")
    else:
        print("Invalid contact index. No contact was deleted.")
    return