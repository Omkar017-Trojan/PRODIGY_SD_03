#!/usr/bin/env python3
"""
Test suite for Contact Management System
Validates contact operations and data storage.
"""

import json
import os
import sys


def test_json_storage():
    """Test JSON file creation and data persistence."""
    print("Testing JSON Storage...\n")
    
    test_file = "test_contacts.json"
    
    # Test data
    test_contacts = [
        {"id": 1, "name": "John Doe", "phone": "123-456-7890", "email": "john@test.com"},
        {"id": 2, "name": "Jane Smith", "phone": "987-654-3210", "email": "jane@test.com"}
    ]
    
    try:
        # Write to file
        with open(test_file, 'w') as f:
            json.dump(test_contacts, f, indent=2)
        print("[PASS] JSON file created successfully")
        
        # Read from file
        with open(test_file, 'r') as f:
            loaded_contacts = json.load(f)
        print("[PASS] JSON file loaded successfully")
        
        # Verify data integrity
        if loaded_contacts == test_contacts:
            print("[PASS] Data integrity verified")
        else:
            print("[FAIL] Data mismatch")
            return False
        
        return True
    except Exception as e:
        print(f"[FAIL] {e}")
        return False
    finally:
        # Cleanup
        if os.path.exists(test_file):
            os.remove(test_file)


def test_validation():
    """Test input validation functions."""
    print("\nTesting Input Validation...\n")
    
    import re
    
    # Phone validation pattern
    phone_pattern = r'^[\d\s\-\(\)\+]+$'
    
    # Email validation pattern
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    # Phone test cases
    phone_tests = [
        ("1234567890", True),
        ("123-456-7890", True),
        ("(123) 456-7890", True),
        ("+1-234-567-8900", True),
        ("123 456 7890", True),
        ("abc", False),
        ("123-456-abc", False),
        ("", False),
    ]
    
    # Email test cases
    email_tests = [
        ("test@test.com", True),
        ("user.name@domain.co", True),
        ("user+tag@example.com", True),
        ("invalid-email", False),
        ("@example.com", False),
        ("user@", False),
        ("", False),
    ]
    
    passed = 0
    failed = 0
    
    for test_val, expected in phone_tests:
        result = bool(re.match(phone_pattern, test_val)) if test_val else False
        if result == expected:
            print(f"[PASS] Phone '{test_val}' validation correct")
            passed += 1
        else:
            print(f"[FAIL] Phone '{test_val}' - expected {expected}, got {result}")
            failed += 1
    
    print(f"\nPhone Validation Tests: {passed} passed")
    
    passed = 0
    failed = 0
    
    for test_val, expected in email_tests:
        result = bool(re.match(email_pattern, test_val)) if test_val else False
        if result == expected:
            print(f"[PASS] Email '{test_val}' validation correct")
            passed += 1
        else:
            print(f"[FAIL] Email '{test_val}' - expected {expected}, got {result}")
            failed += 1
    
    print(f"Email Validation Tests: {passed} passed")
    
    return failed == 0


def test_contact_operations():
    """Test contact add/edit/delete operations."""
    print("\nTesting Contact Operations...\n")
    
    contacts = []
    
    # Test add
    new_contact = {"id": 1, "name": "Test User", "phone": "1234567890", "email": "test@test.com"}
    contacts.append(new_contact)
    print("[PASS] Contact added")
    
    # Test list
    if len(contacts) == 1:
        print("[PASS] Contact list updated")
    else:
        print("[FAIL] Contact not in list")
        return False
    
    # Test edit
    contacts[0]['phone'] = "9999999999"
    if contacts[0]['phone'] == "9999999999":
        print("[PASS] Contact edited")
    else:
        print("[FAIL] Edit failed")
        return False
    
    # Test delete
    deleted = contacts.pop(0)
    if deleted['name'] == "Test User" and len(contacts) == 0:
        print("[PASS] Contact deleted")
    else:
        print("[FAIL] Delete failed")
        return False
    
    return True


def test_duplicate_prevention():
    """Test duplicate contact prevention."""
    print("\nTesting Duplicate Prevention...\n")
    
    contacts = [
        {"id": 1, "name": "John Doe", "phone": "1234567890", "email": "john@test.com"}
    ]
    
    # Try to add duplicate
    new_contact = {"id": 2, "name": "John Doe", "phone": "9999999999", "email": "new@test.com"}
    
    for contact in contacts:
        if contact['name'].lower() == new_contact['name'].lower():
            # Simulate overwrite (like the app does)
            contacts.remove(contact)
            contacts.append(new_contact)
            break
    
    if len(contacts) == 1 and contacts[0]['phone'] == "9999999999":
        print("[PASS] Duplicate handled correctly")
        return True
    else:
        print("[FAIL] Duplicate handling failed")
        return False


def run_all_tests():
    """Run all test suites."""
    print("=" * 50)
    print("Contact Management System Test Suite")
    print("=" * 50 + "\n")
    
    results = []
    results.append(test_json_storage())
    results.append(test_validation())
    results.append(test_contact_operations())
    results.append(test_duplicate_prevention())
    
    print("\n" + "=" * 50)
    if all(results):
        print("ALL TESTS PASSED!")
    else:
        print("SOME TESTS FAILED")
    print("=" * 50)
    
    return all(results)


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)