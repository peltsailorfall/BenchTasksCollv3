# Contact Manager Task
# Implemented task from junteng_dev branch

class ContactManager:
    def __init__(self):
        self.contacts = []
    
    def add_contact(self, contact):
        self.contacts.append(contact)
    
    def get_contacts(self):
        return self.contacts
