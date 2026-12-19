"""
Library Management System - Authentication Module
Handles user registration, login, and password hashing with bcrypt
"""

import bcrypt
import hashlib
from typing import Optional, Dict, Any
from storage import CSVStorage
from models import Member
from datetime import datetime

# Session storage (in production, use proper session management)
session = {}

def hash_password(password: str) -> str:
    """Hash password using bcrypt"""
    try:
        # Use bcrypt for secure password hashing
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')
    except ImportError:
        # Fallback to SHA-256 if bcrypt is not available
        return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password: str, hashed: str) -> bool:
    """Verify password against hash"""
    try:
        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
    except ImportError:
        # Fallback verification for SHA-256
        return hashlib.sha256(password.encode()).hexdigest() == hashed

def register_member(name: str, email: str, password: str, storage: CSVStorage) -> bool:
    """Register a new member"""
    members = storage.load_members()

    # Generate new member ID
    member_id = str(len(members) + 1001)  # Start from 1001 as per example

    # Check for duplicate member ID (shouldn't happen with this logic, but good practice)
    for member in members:
        if member.member_id == member_id:
            member_id = str(int(member_id) + 1)

    # Hash password
    password_hash = hash_password(password)

    # Create new member
    join_date = datetime.now().strftime('%Y-%m-%d')
    new_member = Member(member_id, name, password_hash, email, join_date)

    # Add to members list and save
    members.append(new_member)
    storage.save_members(members)

    print(f"Member registered successfully! Member ID: {member_id}")
    return True

def login(member_id: str, password: str, storage: CSVStorage) -> Optional[str]:
    """Login member and return role (Member/Librarian)"""
    member = storage.find_member_by_id(member_id)

    if not member:
        return None

    if verify_password(password, member.password_hash):
        # Store logged-in user in session
        session['user_id'] = member_id
        session['user_name'] = member.name

        # Determine role (simple logic: ID 1001 is librarian, others are members)
        role = 'Librarian' if member_id == '1001' else 'Member'
        session['role'] = role

        return role

    return None

def logout():
    """Logout current user"""
    global session
    session.clear()
    print("Logged out successfully!")

def get_current_user() -> Dict[str, Any]:
    """Get current logged-in user info"""
    return session.copy()

def is_logged_in() -> bool:
    """Check if user is logged in"""
    return 'user_id' in session

def is_librarian() -> bool:
    """Check if current user is librarian"""
    return session.get('role') == 'Librarian'
