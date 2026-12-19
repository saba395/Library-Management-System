"""
Library Management System - Main Application
Complete console-based library management system with role-based access
"""

import sys
import os
from datetime import datetime, timedelta
from typing import List, Optional

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models import Book, Member, Loan
from storage import CSVStorage
import auth

class LibraryManagementSystem:
    """Main Library Management System class"""

    def __init__(self, data_dir: str = 'data'):
        self.storage = CSVStorage(data_dir)
        self.initialize_sample_data()

    def initialize_sample_data(self):
        """Initialize with sample data if files are empty"""
        books = self.storage.load_books()
        members = self.storage.load_members()

        # Add sample books if none exist
        if not books:
            sample_books = [
                Book("9780132350884", "Clean Code", "Robert C. Martin", 5, 3),
                Book("9780201616224", "Design Patterns", "Gang of Four", 3, 2),
                Book("9780134685991", "Effective Java", "Joshua Bloch", 4, 4),
            ]
            self.storage.save_books(sample_books)

        # Add default librarian if no members exist
        if not members:
            # Create default librarian account
            auth.register_member("Ananya Singh", "ananya@gmail.com", "$2b$12$...", self.storage)

    def run(self):
        """Main application loop"""
        print("=== Library Management System ===")
        print("Welcome to the Library Management System!")

        while True:
            if not auth.is_logged_in():
                self.show_login_menu()
            else:
                user = auth.get_current_user()
                if user['role'] == 'Librarian':
                    self.show_librarian_menu()
                else:
                    self.show_member_menu()

    def show_login_menu(self):
        """Display login/register menu"""
        print("\n=== Login Menu ===")
        print("1. Login")
        print("2. Register as Member")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            self.login()
        elif choice == '2':
            self.register()
        elif choice == '3':
            print("Thank you for using Library Management System!")
            sys.exit(0)
        else:
            print("Invalid choice. Please try again.")

    def login(self):
        """Handle user login"""
        print("\n=== Login ===")
        member_id = input("Enter Member ID: ").strip()
        password = input("Enter Password: ").strip()

        role = auth.login(member_id, password, self.storage)

        if role:
            user = auth.get_current_user()
            print(f"Login successful! Welcome {user['user_name']} ({role})")
        else:
            print("Invalid credentials. Please try again.")

    def register(self):
        """Handle member registration"""
        print("\n=== Register New Member ===")
        name = input("Enter your name: ").strip()
        email = input("Enter your email: ").strip()
        password = input("Enter password: ").strip()

        if auth.register_member(name, email, password, self.storage):
            print("Registration successful! You can now login.")
        else:
            print("Registration failed. Please try again.")

    def show_librarian_menu(self):
        """Display librarian dashboard"""
        user = auth.get_current_user()
        print(f"\n=== Librarian Dashboard ===")
        print(f"Welcome, {user['user_name']}!")
        print("1. Add Book")
        print("2. Register Member")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Overdue List")
        print("6. View All Books")
        print("7. View All Members")
        print("8. Logout")

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            self.add_book()
        elif choice == '2':
            self.register_member_by_librarian()
        elif choice == '3':
            self.issue_book()
        elif choice == '4':
            self.return_book()
        elif choice == '5':
            self.show_overdue_list()
        elif choice == '6':
            self.view_all_books()
        elif choice == '7':
            self.view_all_members()
        elif choice == '8':
            auth.logout()
        else:
            print("Invalid choice. Please try again.")

    def show_member_menu(self):
        """Display member dashboard"""
        user = auth.get_current_user()
        print(f"\n=== Member Dashboard ===")
        print(f"Welcome, {user['user_name']}!")
        print("1. Search Catalogue")
        print("2. Borrow Book")
        print("3. My Loan History")
        print("4. Logout")

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            self.search_catalogue()
        elif choice == '2':
            self.borrow_book()
        elif choice == '3':
            self.view_loan_history()
        elif choice == '4':
            auth.logout()
        else:
            print("Invalid choice. Please try again.")

    def add_book(self):
        """Add a new book (Librarian only)"""
        print("\n=== Add Book ===")
        isbn = input("Enter ISBN: ").strip()
        title = input("Enter Title: ").strip()
        author = input("Enter Author: ").strip()
        copies = int(input("Enter Number of Copies: "))

        # Check if book already exists
        existing_book = self.storage.find_book_by_isbn(isbn)
        if existing_book:
            print("Book with this ISBN already exists!")
            return

        # Create and save new book
        new_book = Book(isbn, title, author, copies, copies)
        books = self.storage.load_books()
        books.append(new_book)
        self.storage.save_books(books)

        print(f"Book '{title}' added successfully!")

    def register_member_by_librarian(self):
        """Register a new member (Librarian only)"""
        print("\n=== Register Member ===")
        name = input("Enter member name: ").strip()
        email = input("Enter member email: ").strip()
        password = input("Enter default password: ").strip()

        auth.register_member(name, email, password, self.storage)

    def issue_book(self):
        """Issue a book to a member (Librarian only)"""
        print("\n=== Issue Book ===")
        isbn = input("Enter ISBN to issue: ").strip()
        member_id = input("Enter Member ID: ").strip()

        # Validate book exists and is available
        book = self.storage.find_book_by_isbn(isbn)
        if not book:
            print("Book not found!")
            return

        if book.copies_available <= 0:
            print("Book not available!")
            return

        # Validate member exists
        member = self.storage.find_member_by_id(member_id)
        if not member:
            print("Member not found!")
            return

        # Create loan record
        loans = self.storage.load_loans()
        loan_id = str(len(loans) + 1)
        issue_date = datetime.now().strftime('%Y-%m-%d')
        due_date = (datetime.now() + timedelta(days=14)).strftime('%Y-%m-%d')

        new_loan = Loan(loan_id, member_id, isbn, issue_date, due_date)
        loans.append(new_loan)
        self.storage.save_loans(loans)

        # Update book availability
        book.copies_available -= 1
        books = self.storage.load_books()
        for i, b in enumerate(books):
            if b.isbn == isbn:
                books[i] = book
                break
        self.storage.save_books(books)

        print(f"Book issued successfully! Due date: {due_date}")

    def return_book(self):
        """Return a book (Librarian only)"""
        print("\n=== Return Book ===")
        isbn = input("Enter ISBN to return: ").strip()
        member_id = input("Enter Member ID: ").strip()

        # Find active loan
        loans = self.storage.load_loans()
        loan_found = None

        for loan in loans:
            if loan.isbn == isbn and loan.member_id == member_id and not loan.return_date:
                loan_found = loan
                break

        if not loan_found:
            print("No active loan found for this book and member!")
            return

        # Update loan with return date
        loan_found.return_date = datetime.now().strftime('%Y-%m-%d')
        self.storage.save_loans(loans)

        # Update book availability
        book = self.storage.find_book_by_isbn(isbn)
        book.copies_available += 1
        books = self.storage.load_books()
        for i, b in enumerate(books):
            if b.isbn == isbn:
                books[i] = book
                break
        self.storage.save_books(books)

        print("Book returned successfully!")

    def show_overdue_list(self):
        """Show overdue books list (Librarian only)"""
        print("\n=== Overdue Books ===")
        loans = self.storage.load_loans()
        overdue_loans = []

        for loan in loans:
            if loan.is_overdue():
                overdue_loans.append(loan)

        if not overdue_loans:
            print("No overdue books!")
            return

        print(f"{'Loan ID':<10} {'Member ID':<12} {'ISBN':<15} {'Due Date':<12}")
        print("-" * 50)
        for loan in overdue_loans:
            print(f"{loan.loan_id:<10} {loan.member_id:<12} {loan.isbn:<15} {loan.due_date:<12}")

    def view_all_books(self):
        """View all books in the library"""
        print("\n=== All Books ===")
        books = self.storage.load_books()

        if not books:
            print("No books in the library!")
            return

        print(f"{'ISBN':<15} {'Title':<25} {'Author':<20} {'Available/Total':<15}")
        print("-" * 75)
        for book in books:
            print(f"{book.isbn:<15} {book.title:<25} {book.author:<20} {book.copies_available}/{book.copies_total:<15}")

    def view_all_members(self):
        """View all members (Librarian only)"""
        print("\n=== All Members ===")
        members = self.storage.load_members()

        if not members:
            print("No members registered!")
            return

        print(f"{'Member ID':<12} {'Name':<20} {'Email':<25} {'Join Date':<12}")
        print("-" * 70)
        for member in members:
            print(f"{member.member_id:<12} {member.name:<20} {member.email:<25} {member.join_date:<12}")

    def search_catalogue(self):
        """Search book catalogue"""
        print("\n=== Search Catalogue ===")
        search_term = input("Enter title or author to search: ").strip().lower()

        books = self.storage.load_books()
        matching_books = []

        for book in books:
            if search_term in book.title.lower() or search_term in book.author.lower():
                matching_books.append(book)

        if not matching_books:
            print("No books found matching your search!")
            return

        print(f"{'ISBN':<15} {'Title':<25} {'Author':<20} {'Available':<10}")
        print("-" * 70)
        for book in matching_books:
            availability = "Yes" if book.copies_available > 0 else "No"
            print(f"{book.isbn:<15} {book.title:<25} {book.author:<20} {availability:<10}")

    def borrow_book(self):
        """Borrow a book (Member only)"""
        print("\n=== Borrow Book ===")
        isbn = input("Enter ISBN of book to borrow: ").strip()

        # Check if book exists and is available
        book = self.storage.find_book_by_isbn(isbn)
        if not book:
            print("Book not found!")
            return

        if book.copies_available <= 0:
            print("Book not available for borrowing!")
            return

        # Create loan request (in real system, this would need librarian approval)
        user = auth.get_current_user()
        print(f"Borrow request for '{book.title}' has been submitted.")
        print("Please visit the library to complete the borrowing process.")

        # For demo purposes, let's auto-approve the borrow request
        loans = self.storage.load_loans()
        loan_id = str(len(loans) + 1)
        issue_date = datetime.now().strftime('%Y-%m-%d')
        due_date = (datetime.now() + timedelta(days=14)).strftime('%Y-%m-%d')

        new_loan = Loan(loan_id, user['user_id'], isbn, issue_date, due_date)
        loans.append(new_loan)
        self.storage.save_loans(loans)

        # Update book availability
        book.copies_available -= 1
        books = self.storage.load_books()
        for i, b in enumerate(books):
            if b.isbn == isbn:
                books[i] = book
                break
        self.storage.save_books(books)

        print(f"Book borrowed successfully! Due date: {due_date}")

    def view_loan_history(self):
        """View loan history for current member"""
        print("\n=== My Loan History ===")
        user = auth.get_current_user()
        loans = self.storage.load_loans()

        member_loans = [loan for loan in loans if loan.member_id == user['user_id']]

        if not member_loans:
            print("No loan history found!")
            return

        print(f"{'ISBN':<15} {'Issue Date':<12} {'Due Date':<12} {'Return Date':<12} {'Status':<10}")
        print("-" * 65)
        for loan in member_loans:
            status = "Returned" if loan.return_date else ("Overdue" if loan.is_overdue() else "Active")
            return_date = loan.return_date or "Not returned"
            print(f"{loan.isbn:<15} {loan.issue_date:<12} {loan.due_date:<12} {return_date:<12} {status:<10}")

def main():
    """Main function to run the library management system"""
    import argparse

    parser = argparse.ArgumentParser(description='Library Management System')
    parser.add_argument('--data-dir', default='./data', help='Directory to store CSV files')
    args = parser.parse_args()

    # Create and run the library system
    library_system = LibraryManagementSystem(args.data_dir)

    try:
        library_system.run()
    except KeyboardInterrupt:
        print("\n\nThank you for using Library Management System!")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
