from contacts.contacts import Contact

# Function to mark a contact as favorite
def mark_favorite(contacts_list, user_index):
    if 1 <= user_index <= len(contacts_list):
        contacts_list[user_index - 1].mark_favorite()
        print(f"Contact {contacts_list[user_index - 1].name} marked as favorite.")
    else:
        print("Invalid contact index.")

# Function to unmark a contact as favorite
def unmark_favorite(contacts_list, user_index):
    if 1 <= user_index <= len(contacts_list):
        contacts_list[user_index - 1].unmark_favorite()
        print(f"Contact {contacts_list[user_index - 1].name} unmarked as favorite.")
    else:
        print("Invalid contact index.")
    return

# Function to list all favorite contacts
def list_favorites(contacts_list):
    print("\nFavorite Contacts List:")
    favorites = [c for c in contacts_list if c.is_favorite]
    if not favorites:
        print("No favorite contacts available.")
        return
    for i, contact in enumerate(favorites, start=1):
        print(f"{i}. Name: {contact.name} - Email: {contact.email} - Phone: {contact.phone}")
    return