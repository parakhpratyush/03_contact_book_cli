import json
import os

class Contact:
    def __init__(self, name, phone, email=""):
        self.name = name.strip().title()  # "parakh pratyush" → "Parakh Pratyush"
        self.phone = phone.strip()
        self.email = email.strip().lower()
    
    def to_dict(self):
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email
        }
    
    def __str__(self):
        return f"📞 {self.name} | Phone: {self.phone} | Email: {self.email or 'N/A'}"


class ContactBook:
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = {}  # name.lower() → Contact object
        self.load()
    
    def load(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                data = json.load(f)
                for entry in data:
                    c = Contact(entry['name'], entry['phone'], entry['email'])
                    self.contacts[c.name.lower()] = c
    
    def save(self):
        with open(self.filename, 'w') as f:
            json.dump([c.to_dict() for c in self.contacts.values()], f, indent=2)
    
    def add(self, name, phone, email=""):
        key = name.strip().lower()
        if key in self.contacts:
            print(f"⚠️  Contact '{name}' already exists. Use update instead.")
            return
        contact = Contact(name, phone, email)
        self.contacts[key] = contact
        self.save()
        print(f"✅ Added: {contact}")
    
    def search(self, query):
        query = query.lower()
        results = [c for key, c in self.contacts.items() if query in key or query in c.phone]
        if results:
            print(f"\n🔍 Found {len(results)} contact(s):")
            for c in results:
                print(f"   {c}")
        else:
            print(f"❌ No contacts found for '{query}'")
    
    def update(self, name, new_phone=None, new_email=None):
        key = name.strip().lower()
        if key not in self.contacts:
            print(f"❌ Contact '{name}' not found.")
            return
        if new_phone:
            self.contacts[key].phone = new_phone
        if new_email:
            self.contacts[key].email = new_email
        self.save()
        print(f"✅ Updated: {self.contacts[key]}")
    
    def delete(self, name):
        key = name.strip().lower()
        if key not in self.contacts:
            print(f"❌ Contact '{name}' not found.")
            return
        deleted = self.contacts.pop(key)
        self.save()
        print(f"🗑️  Deleted: {deleted.name}")
    
    def list_all(self):
        if not self.contacts:
            print("📭 No contacts saved yet.")
            return
        print(f"\n📒 All Contacts ({len(self.contacts)}):")
        print("─" * 50)
        for c in sorted(self.contacts.values(), key=lambda x: x.name):
            print(f"   {c}")
        print("─" * 50)


def main():
    book = ContactBook()
    
    menu = """
╔══════════════════════════════╗
║       CONTACT BOOK CLI       ║
╠══════════════════════════════╣
║  1. Add contact              ║
║  2. Search contact           ║
║  3. Update contact           ║
║  4. Delete contact           ║
║  5. List all contacts        ║
║  6. Exit                     ║
╚══════════════════════════════╝
"""
    
    while True:
        print(menu)
        choice = input("Enter choice (1-6): ").strip()
        
        if choice == '1':
            name = input("Name: ")
            phone = input("Phone: ")
            email = input("Email (optional, press Enter to skip): ")
            book.add(name, phone, email)
        
        elif choice == '2':
            query = input("Search by name or phone: ")
            book.search(query)
        
        elif choice == '3':
            name = input("Name to update: ")
            phone = input("New phone (press Enter to skip): ")
            email = input("New email (press Enter to skip): ")
            book.update(name, phone or None, email or None)
        
        elif choice == '4':
            name = input("Name to delete: ")
            confirm = input(f"Delete '{name}'? (y/n): ")
            if confirm.lower() == 'y':
                book.delete(name)
        
        elif choice == '5':
            book.list_all()
        
        elif choice == '6':
            print("👋 Goodbye!")
            break
        
        else:
            print("❌ Invalid choice. Enter 1-6.")

if __name__ == "__main__":
    main()