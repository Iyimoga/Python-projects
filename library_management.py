import json
import datetime
from typing import List, Dict, Optional

class Book:
    def __init__(self, book_id: int, title: str, author: str, isbn: str, copies: int = 1):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.isbn = isbn
        self.total_copies = copies
        self.available_copies = copies
        self.borrowed_by = []  # List of member IDs who borrowed this book
    
    def to_dict(self):
        return {
            'book_id': self.book_id,
            'title': self.title,
            'author': self.author,
            'isbn': self.isbn,
            'total_copies': self.total_copies,
            'available_copies': self.available_copies,
            'borrowed_by': self.borrowed_by
        }
    
    @classmethod
    def from_dict(cls, data):
        book = cls(data['book_id'], data['title'], data['author'], data['isbn'], data['total_copies'])
        book.available_copies = data['available_copies']
        book.borrowed_by = data['borrowed_by']
        return book

class Member:
    def __init__(self, member_id: int, name: str, email: str, phone: str):
        self.member_id = member_id
        self.name = name
        self.email = email
        self.phone = phone
        self.borrowed_books = []  # List of book IDs
        self.join_date = datetime.datetime.now().strftime("%Y-%m-%d")
    
    def to_dict(self):
        return {
            'member_id': self.member_id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'borrowed_books': self.borrowed_books,
            'join_date': self.join_date
        }
    
    @classmethod
    def from_dict(cls, data):
        member = cls(data['member_id'], data['name'], data['email'], data['phone'])
        member.borrowed_books = data['borrowed_books']
        member.join_date = data['join_date']
        return member

class Transaction:
    def __init__(self, transaction_id: int, member_id: int, book_id: int, action: str):
        self.transaction_id = transaction_id
        self.member_id = member_id
        self.book_id = book_id
        self.action = action  # 'borrow' or 'return'
        self.date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def to_dict(self):
        return {
            'transaction_id': self.transaction_id,
            'member_id': self.member_id,
            'book_id': self.book_id,
            'action': self.action,
            'date': self.date
        }
    
    @classmethod
    def from_dict(cls, data):
        transaction = cls(data['transaction_id'], data['member_id'], data['book_id'], data['action'])
        transaction.date = data['date']
        return transaction

class LibraryManagementSystem:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.transactions = {}
        self.next_book_id = 1
        self.next_member_id = 1
        self.next_transaction_id = 1
        self.data_file = "library_data.json"
        self.load_data()
    
    def save_data(self):
        """Save all data to JSON file"""
        data = {
            'books': {str(k): v.to_dict() for k, v in self.books.items()},
            'members': {str(k): v.to_dict() for k, v in self.members.items()},
            'transactions': {str(k): v.to_dict() for k, v in self.transactions.items()},
            'next_book_id': self.next_book_id,
            'next_member_id': self.next_member_id,
            'next_transaction_id': self.next_transaction_id
        }
        try:
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
            print("Data saved successfully!")
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def load_data(self):
        """Load data from JSON file"""
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
            
            self.books = {int(k): Book.from_dict(v) for k, v in data.get('books', {}).items()}
            self.members = {int(k): Member.from_dict(v) for k, v in data.get('members', {}).items()}
            self.transactions = {int(k): Transaction.from_dict(v) for k, v in data.get('transactions', {}).items()}
            self.next_book_id = data.get('next_book_id', 1)
            self.next_member_id = data.get('next_member_id', 1)
            self.next_transaction_id = data.get('next_transaction_id', 1)
            
            print("Data loaded successfully!")
        except FileNotFoundError:
            print("No existing data found. Starting fresh!")
        except Exception as e:
            print(f"Error loading data: {e}")
    
    def add_book(self, title: str, author: str, isbn: str, copies: int = 1):
        """Add a new book to the library"""
        book = Book(self.next_book_id, title, author, isbn, copies)
        self.books[self.next_book_id] = book
        self.next_book_id += 1
        print(f"Book '{title}' added successfully with ID: {book.book_id}")
        return book.book_id
    
    def add_member(self, name: str, email: str, phone: str):
        """Add a new member to the library"""
        member = Member(self.next_member_id, name, email, phone)
        self.members[self.next_member_id] = member
        self.next_member_id += 1
        print(f"Member '{name}' added successfully with ID: {member.member_id}")
        return member.member_id
    
    def search_books(self, query: str):
        """Search books by title or author"""
        results = []
        query = query.lower()
        for book in self.books.values():
            if query in book.title.lower() or query in book.author.lower():
                results.append(book)
        return results
    
    def display_books(self):
        """Display all books in the library"""
        if not self.books:
            print("No books in the library.")
            return
        
        print("\n" + "="*80)
        print(f"{'ID':<5} {'Title':<25} {'Author':<20} {'ISBN':<15} {'Available/Total':<15}")
        print("="*80)
        for book in self.books.values():
            print(f"{book.book_id:<5} {book.title[:24]:<25} {book.author[:19]:<20} {book.isbn:<15} {book.available_copies}/{book.total_copies:<15}")
    
    def display_members(self):
        """Display all members"""
        if not self.members:
            print("No members registered.")
            return
        
        print("\n" + "="*70)
        print(f"{'ID':<5} {'Name':<20} {'Email':<25} {'Phone':<15} {'Books Borrowed':<10}")
        print("="*70)
        for member in self.members.values():
            print(f"{member.member_id:<5} {member.name[:19]:<20} {member.email[:24]:<25} {member.phone:<15} {len(member.borrowed_books):<10}")
    
    def borrow_book(self, member_id: int, book_id: int):
        """Allow a member to borrow a book"""
        if member_id not in self.members:
            print("Member not found!")
            return False
        
        if book_id not in self.books:
            print("Book not found!")
            return False
        
        member = self.members[member_id]
        book = self.books[book_id]
        
        if book.available_copies <= 0:
            print("No copies available for borrowing!")
            return False
        
        if book_id in member.borrowed_books:
            print("Member has already borrowed this book!")
            return False
        
        # Process borrowing
        book.available_copies -= 1
        book.borrowed_by.append(member_id)
        member.borrowed_books.append(book_id)
        
        # Create transaction record
        transaction = Transaction(self.next_transaction_id, member_id, book_id, 'borrow')
        self.transactions[self.next_transaction_id] = transaction
        self.next_transaction_id += 1
        
        print(f"Book '{book.title}' borrowed successfully by {member.name}")
        return True
    
    def return_book(self, member_id: int, book_id: int):
        """Allow a member to return a book"""
        if member_id not in self.members:
            print("Member not found!")
            return False
        
        if book_id not in self.books:
            print("Book not found!")
            return False
        
        member = self.members[member_id]
        book = self.books[book_id]
        
        if book_id not in member.borrowed_books:
            print("Member has not borrowed this book!")
            return False
        
        # Process return
        book.available_copies += 1
        book.borrowed_by.remove(member_id)
        member.borrowed_books.remove(book_id)
        
        # Create transaction record
        transaction = Transaction(self.next_transaction_id, member_id, book_id, 'return')
        self.transactions[self.next_transaction_id] = transaction
        self.next_transaction_id += 1
        
        print(f"Book '{book.title}' returned successfully by {member.name}")
        return True
    
    def display_member_books(self, member_id: int):
        """Display books borrowed by a specific member"""
        if member_id not in self.members:
            print("Member not found!")
            return
        
        member = self.members[member_id]
        if not member.borrowed_books:
            print(f"{member.name} has not borrowed any books.")
            return
        
        print(f"\nBooks borrowed by {member.name}:")
        print("-" * 50)
        for book_id in member.borrowed_books:
            book = self.books[book_id]
            print(f"ID: {book.book_id} - {book.title} by {book.author}")
    
    def display_transaction_history(self):
        """Display transaction history"""
        if not self.transactions:
            print("No transactions found.")
            return
        
        print("\n" + "="*80)
        print(f"{'Transaction ID':<15} {'Member':<20} {'Book':<25} {'Action':<10} {'Date':<20}")
        print("="*80)
        for transaction in sorted(self.transactions.values(), key=lambda x: x.transaction_id, reverse=True):
            member_name = self.members[transaction.member_id].name
            book_title = self.books[transaction.book_id].title[:24]
            print(f"{transaction.transaction_id:<15} {member_name[:19]:<20} {book_title:<25} {transaction.action.title():<10} {transaction.date:<20}")

def main():
    library = LibraryManagementSystem()
    
    while True:
        print("\n" + "="*50)
        print("        LIBRARY MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Add Book")
        print("2. Add Member")
        print("3. Display Books")
        print("4. Display Members")
        print("5. Search Books")
        print("6. Borrow Book")
        print("7. Return Book")
        print("8. View Member's Books")
        print("9. Transaction History")
        print("10. Save Data")
        print("11. Exit")
        print("-" * 50)
        
        try:
            choice = int(input("Enter your choice (1-11): "))
            
            if choice == 1:
                print("\n--- Add New Book ---")
                title = input("Enter book title: ").strip()
                author = input("Enter author name: ").strip()
                isbn = input("Enter ISBN: ").strip()
                try:
                    copies = int(input("Enter number of copies (default 1): ") or 1)
                except ValueError:
                    copies = 1
                library.add_book(title, author, isbn, copies)
            
            elif choice == 2:
                print("\n--- Add New Member ---")
                name = input("Enter member name: ").strip()
                email = input("Enter email: ").strip()
                phone = input("Enter phone number: ").strip()
                library.add_member(name, email, phone)
            
            elif choice == 3:
                print("\n--- All Books ---")
                library.display_books()
            
            elif choice == 4:
                print("\n--- All Members ---")
                library.display_members()
            
            elif choice == 5:
                print("\n--- Search Books ---")
                query = input("Enter title or author to search: ").strip()
                results = library.search_books(query)
                if results:
                    print(f"\nFound {len(results)} book(s):")
                    print("-" * 70)
                    for book in results:
                        print(f"ID: {book.book_id} - {book.title} by {book.author} (Available: {book.available_copies}/{book.total_copies})")
                else:
                    print("No books found matching your search.")
            
            elif choice == 6:
                print("\n--- Borrow Book ---")
                try:
                    member_id = int(input("Enter member ID: "))
                    book_id = int(input("Enter book ID: "))
                    library.borrow_book(member_id, book_id)
                except ValueError:
                    print("Please enter valid numeric IDs.")
            
            elif choice == 7:
                print("\n--- Return Book ---")
                try:
                    member_id = int(input("Enter member ID: "))
                    book_id = int(input("Enter book ID: "))
                    library.return_book(member_id, book_id)
                except ValueError:
                    print("Please enter valid numeric IDs.")
            
            elif choice == 8:
                print("\n--- Member's Books ---")
                try:
                    member_id = int(input("Enter member ID: "))
                    library.display_member_books(member_id)
                except ValueError:
                    print("Please enter a valid member ID.")
            
            elif choice == 9:
                print("\n--- Transaction History ---")
                library.display_transaction_history()
            
            elif choice == 10:
                library.save_data()
            
            elif choice == 11:
                library.save_data()
                print("Thank you for using Library Management System!")
                break
            
            else:
                print("Invalid choice! Please enter a number between 1-11.")
        
        except ValueError:
            print("Invalid input! Please enter a number.")
        except KeyboardInterrupt:
            print("\n\nProgram interrupted. Saving data...")
            library.save_data()
            break

if __name__ == "__main__":
    main()