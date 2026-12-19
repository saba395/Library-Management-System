"""
Library Management System - Storage Helper Functions
Handles CSV file read/write operations for books, members, and loans
"""

import csv
import os
from typing import List, Optional
from models import Book, Member, Loan

class CSVStorage:
    """Helper class for CSV file operations"""

    def __init__(self, data_dir: str = 'data'):
        self.data_dir = data_dir
        self.books_file = os.path.join(data_dir, 'books.csv')
        self.members_file = os.path.join(data_dir, 'members.csv')
        self.loans_file = os.path.join(data_dir, 'loans.csv')

        # Create data directory if it doesn't exist
        os.makedirs(data_dir, exist_ok=True)

        # Initialize CSV files with headers if they don't exist
        self._init_csv_files()

    def _init_csv_files(self):
        """Initialize CSV files with headers if they don't exist"""
        if not os.path.exists(self.books_file):
            with open(self.books_file, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['ISBN', 'Title', 'Author', 'CopiesTotal', 'CopiesAvailable'])

        if not os.path.exists(self.members_file):
            with open(self.members_file, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['MemberID', 'Name', 'PasswordHash', 'Email', 'JoinDate'])

        if not os.path.exists(self.loans_file):
            with open(self.loans_file, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['LoanID', 'MemberID', 'ISBN', 'IssueDate', 'DueDate', 'ReturnDate'])

    def load_books(self) -> List[Book]:
        """Load all books from CSV file"""
        books = []
        try:
            with open(self.books_file, 'r', newline='') as f:
                reader = csv.reader(f)
                next(reader)  # Skip header
                for row in reader:
                    if row:  # Skip empty rows
                        books.append(Book.from_csv_row(row))
        except FileNotFoundError:
            pass
        return books

    def save_books(self, books: List[Book]):
        """Save books to CSV file"""
        with open(self.books_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['ISBN', 'Title', 'Author', 'CopiesTotal', 'CopiesAvailable'])
            for book in books:
                writer.writerow(book.to_csv_row())

    def load_members(self) -> List[Member]:
        """Load all members from CSV file"""
        members = []
        try:
            with open(self.members_file, 'r', newline='') as f:
                reader = csv.reader(f)
                next(reader)  # Skip header
                for row in reader:
                    if row:  # Skip empty rows
                        members.append(Member.from_csv_row(row))
        except FileNotFoundError:
            pass
        return members

    def save_members(self, members: List[Member]):
        """Save members to CSV file"""
        with open(self.members_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['MemberID', 'Name', 'PasswordHash', 'Email', 'JoinDate'])
            for member in members:
                writer.writerow(member.to_csv_row())

    def load_loans(self) -> List[Loan]:
        """Load all loans from CSV file"""
        loans = []
        try:
            with open(self.loans_file, 'r', newline='') as f:
                reader = csv.reader(f)
                next(reader)  # Skip header
                for row in reader:
                    if row:  # Skip empty rows
                        loans.append(Loan.from_csv_row(row))
        except FileNotFoundError:
            pass
        return loans

    def save_loans(self, loans: List[Loan]):
        """Save loans to CSV file"""
        with open(self.loans_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['LoanID', 'MemberID', 'ISBN', 'IssueDate', 'DueDate', 'ReturnDate'])
            for loan in loans:
                writer.writerow(loan.to_csv_row())

    def find_book_by_isbn(self, isbn: str) -> Optional[Book]:
        """Find a book by ISBN"""
        books = self.load_books()
        for book in books:
            if book.isbn == isbn:
                return book
        return None

    def find_member_by_id(self, member_id: str) -> Optional[Member]:
        """Find a member by ID"""
        members = self.load_members()
        for member in members:
            if member.member_id == member_id:
                return member
        return None
