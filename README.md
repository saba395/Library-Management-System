# Library-Management-System
📋 Project Overview
A complete console-based Library Management System built in Python with CSV file storage. This project implements an end-to-end mini-database system featuring secure user authentication, role-based access control, and CRUD operations for managing books, members, and loans.

🎯 Learning Goals Achieved
✅ Design a mini-database with CSV files.

-Created separate CSV files for books, members, and loans.

-Implemented proper data relationships and integrity.

✅ Model many-to-many relationships (members ↔ loans)

-Members can have multiple loans.

-Books can be loaned to multiple members over time.

-Loan table serves as the junction table.

✅ Practice login, roles, password hashing.

-Secure authentication with bcrypt password hashing.

-Role-based access control (Librarian vs Member)

-Session management for logged-in users.

✅ Implement CRUD operations & due-date logic.

-Complete Create, Read, Update, Delete functionality.

-Automatic due date calculation (14-day loans)

-Overdue detection and reporting.

🏗️ System Architecture
Core Components

models.py - Data classes for Book, Member, and Loan entities

storage.py - CSV file handling and database operations

auth.py - Authentication, password hashing, and session management

main.py - Main application with console interface and business logic

Database Schema (CSV Files)
books.csv:

text ISBN,Title,Author,CopiesTotal,CopiesAvailable 9780132350884,Clean Code,Robert C. Martin,5,3 members.csv:

text MemberID,Name,PasswordHash,Email,JoinDate 1001,Ananya Singh,$2b$12$...,ananya@gmail.com,2025-05-10 loans.csv:

text LoanID,MemberID,ISBN,IssueDate,DueDate,ReturnDate 42,1001,9780132350884,2025-05-15,2025-05-29,

🔐 Role-Based System
Role Permissions
Librarian Add/delete books, register members, issue/return books, view overdue list Member Search catalogue, check availability, see own loan history.

🚀 Key Features Implemented
-Authentication System

-Secure password hashing with bcrypt

-Session-based login system

-Role-based menu access

-Book Management

-Add new books to catalog

-Track total and available copies

-Search by title or author

-Automatic availability updates

-Member Management

-Register new members

-View member information

-Account creation with auto-generated IDs

-Loan System

-Issue books to members

-Return book processing

-Due date tracking (14-day loans)

-Overdue detection and reporting

-Business Rules

-Issue Logic: Decrements CopiesAvailable, creates loan record

-Return Logic: Fills ReturnDate, increments CopiesAvailable

-Overdue Detection: Compares current date with DueDate for active loans

-Validation: Checks for duplicate ISBNs, invalid member IDs, etc.

📱 Console Interface
=== Librarian Dashboard ===

Add Book
Register Member
Issue Book
Return Book
Overdue List
View All Books
View All Members
Logout
=== Member Dashboard ===

Search Catalogue
Borrow Book
My Loan History
Logout
🧪 Testing Suite
-Comprehensive test cases covering:

-Book creation and CSV operations

-Member registration and authentication

-Loan workflow (issue → return)

-Overdue detection logic

-Data persistence and retrieval

📁 Complete File Structure
library_management_system/ ├── main.py # Main application (419 lines) ├── models.py # Data classes (84 lines) ├── storage.py # CSV handlers (123 lines) ├── auth.py # Authentication (97 lines) ├── data/ # CSV database files │ ├── books.csv # Books data │ ├── members.csv # Members data │ └── loans.csv # Loans data ├── tests/ # Test suite │ └── test_issue_return.py ├── README.md # Comprehensive documentation ├── requirements.txt # Dependencies └── run.py # Quick start script

🎮 How to Use
Installation & Setup

bash

Navigate to project directory
cd library_management_system

Install dependencies (optional but recommended)
pip install bcrypt

Run the application
python main.py

Or use the quick start script
python run.py Default Login Credentials

Librarian Account: ID = 1001, Password = password123

Sample Member: ID = 1002, Password = password123

Sample Workflow

Login as Librarian (ID: 1001)

Add a Book: Enter ISBN, title, author, copies

Register Member: Create new member account

Issue Book: Assign book to member (auto-calculates due date)

View Overdue: Check books past due date

Return Book: Process book return and update availability

🔧 Technical Highlights
--Security Features--
-bcrypt password hashing with salt

-SHA-256 fallback if bcrypt unavailable

-Session-based authentication

-Input validation and sanitization

--Data Management--
-Atomic CSV operations

-Data integrity checks

-Automatic ID generation

-Relationship maintenance

--Error Handling--
-File permission checks

-Invalid input validation

-Graceful error messages

--Exception handling--
-Extensibility

-Modular design for easy enhancement

-Configurable data directory

-Command-line argument support

-Clean separation of concerns

📊 Project Statistics
Total Files: 11

Lines of Code: 1,120+

Test Coverage: Core functionality tested

Dependencies: Python 3.7+, bcrypt (optional)

🌟 Advanced Features
Argparse Integration: python main.py --data-dir ./custom_data

Overdue Detection: Automatic calculation based on current date

Copy Management: Real-time availability tracking

Search Functionality: Title and author search with partial matching

Data Validation: ISBN format, duplicate prevention, etc.

🚀 Future Enhancement Ideas
-Web interface with Flask/Django

-Database migration to SQLite/PostgreSQL

-Email notifications for due dates

-Fine calculation system

-Book reservation features

-Advanced reporting and analytics

This complete Library Management System demonstrates all the concepts from your project specification, implementing a robust, extensible, and feature-rich application with proper software engineering practices.
