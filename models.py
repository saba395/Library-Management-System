"""
Library Management System - Data Models
Author: Generated based on project specifications
Date: September 12, 2025
"""

from datetime import datetime, timedelta
from typing import Optional

class Book:
    """Book data class representing a book in the library"""

    def __init__(self, isbn: str, title: str, author: str, copies_total: int, copies_available: int):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.copies_total = copies_total
        self.copies_available = copies_available

    def __str__(self):
        return f"Book(ISBN: {self.isbn}, Title: {self.title}, Author: {self.author}, Available: {self.copies_available}/{self.copies_total})"

    def to_csv_row(self):
        """Convert book object to CSV row format"""
        return [self.isbn, self.title, self.author, str(self.copies_total), str(self.copies_available)]

    @classmethod
    def from_csv_row(cls, row):
        """Create book object from CSV row"""
        return cls(row[0], row[1], row[2], int(row[3]), int(row[4]))

class Member:
    """Member data class representing a library member"""

    def __init__(self, member_id: str, name: str, password_hash: str, email: str, join_date: str):
        self.member_id = member_id
        self.name = name
        self.password_hash = password_hash
        self.email = email
        self.join_date = join_date

    def __str__(self):
        return f"Member(ID: {self.member_id}, Name: {self.name}, Email: {self.email})"

    def to_csv_row(self):
        """Convert member object to CSV row format"""
        return [self.member_id, self.name, self.password_hash, self.email, self.join_date]

    @classmethod
    def from_csv_row(cls, row):
        """Create member object from CSV row"""
        return cls(row[0], row[1], row[2], row[3], row[4])

class Loan:
    """Loan data class representing a book loan transaction"""

    def __init__(self, loan_id: str, member_id: str, isbn: str, issue_date: str, due_date: str, return_date: Optional[str] = None):
        self.loan_id = loan_id
        self.member_id = member_id
        self.isbn = isbn
        self.issue_date = issue_date
        self.due_date = due_date
        self.return_date = return_date

    def __str__(self):
        status = "Returned" if self.return_date else "Active"
        return f"Loan(ID: {self.loan_id}, Member: {self.member_id}, ISBN: {self.isbn}, Status: {status})"

    def to_csv_row(self):
        """Convert loan object to CSV row format"""
        return [self.loan_id, self.member_id, self.isbn, self.issue_date, self.due_date, self.return_date or '']

    @classmethod
    def from_csv_row(cls, row):
        """Create loan object from CSV row"""
        return_date = row[5] if row[5] else None
        return cls(row[0], row[1], row[2], row[3], row[4], return_date)

    def is_overdue(self):
        """Check if loan is overdue"""
        if self.return_date:
            return False
        due_date_obj = datetime.strptime(self.due_date, '%Y-%m-%d')
        return datetime.now() > due_date_obj
