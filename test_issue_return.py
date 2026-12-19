"""
Library Management System - Test Suite
Tests for basic functionality of the library management system
"""

import sys
import os
import unittest
from datetime import datetime, timedelta

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models import Book, Member, Loan
from storage import CSVStorage
import auth

class TestLibraryManagement(unittest.TestCase):
    """Test cases for Library Management System"""

    def setUp(self):
        """Set up test environment"""
        self.storage = CSVStorage('test_data')
        # Clear any existing test data
        self.storage.save_books([])
        self.storage.save_members([])
        self.storage.save_loans([])

    def test_book_creation(self):
        """Test book object creation and CSV operations"""
        book = Book("9780132350884", "Clean Code", "Robert C. Martin", 5, 3)
        self.assertEqual(book.isbn, "9780132350884")
        self.assertEqual(book.title, "Clean Code")
        self.assertEqual(book.copies_available, 3)

        # Test CSV conversion
        csv_row = book.to_csv_row()
        book_from_csv = Book.from_csv_row(csv_row)
        self.assertEqual(book.isbn, book_from_csv.isbn)
        self.assertEqual(book.title, book_from_csv.title)

    def test_member_registration(self):
        """Test member registration and password hashing"""
        success = auth.register_member("Test User", "test@example.com", "password123", self.storage)
        self.assertTrue(success)

        # Check if member was saved
        members = self.storage.load_members()
        self.assertEqual(len(members), 1)
        self.assertEqual(members[0].name, "Test User")

    def test_book_storage(self):
        """Test book storage and retrieval"""
        books = [
            Book("9780132350884", "Clean Code", "Robert C. Martin", 5, 3),
            Book("9780201616224", "Design Patterns", "Gang of Four", 3, 2),
        ]

        self.storage.save_books(books)
        loaded_books = self.storage.load_books()

        self.assertEqual(len(loaded_books), 2)
        self.assertEqual(loaded_books[0].title, "Clean Code")
        self.assertEqual(loaded_books[1].author, "Gang of Four")

    def test_loan_creation(self):
        """Test loan object creation and overdue checking"""
        # Create a loan that's due tomorrow (not overdue)
        due_date = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
        loan = Loan("1", "1001", "9780132350884", "2025-09-01", due_date)
        self.assertFalse(loan.is_overdue())

        # Create an overdue loan
        overdue_date = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')
        overdue_loan = Loan("2", "1001", "9780132350884", "2025-08-01", overdue_date)
        self.assertTrue(overdue_loan.is_overdue())

    def test_issue_return_workflow(self):
        """Test the complete issue and return workflow"""
        # Set up test data
        book = Book("9780132350884", "Clean Code", "Robert C. Martin", 5, 5)
        self.storage.save_books([book])

        auth.register_member("Test Member", "member@example.com", "password", self.storage)

        # Issue book (simulate decreasing availability)
        book.copies_available -= 1
        self.storage.save_books([book])

        # Create loan
        loan = Loan("1", "1001", "9780132350884", "2025-09-12", "2025-09-26")
        self.storage.save_loans([loan])

        # Verify book availability decreased
        loaded_book = self.storage.find_book_by_isbn("9780132350884")
        self.assertEqual(loaded_book.copies_available, 4)

        # Return book (simulate increasing availability)
        loan.return_date = "2025-09-20"
        loaded_book.copies_available += 1
        self.storage.save_books([loaded_book])
        self.storage.save_loans([loan])

        # Verify book availability increased
        returned_book = self.storage.find_book_by_isbn("9780132350884")
        self.assertEqual(returned_book.copies_available, 5)

    def tearDown(self):
        """Clean up test environment"""
        # Remove test data files
        import os
        try:
            os.remove('test_data/books.csv')
            os.remove('test_data/members.csv')
            os.remove('test_data/loans.csv')
            os.rmdir('test_data')
        except FileNotFoundError:
            pass

def run_tests():
    """Run all tests"""
    unittest.main()

if __name__ == '__main__':
    run_tests()
