#!/usr/bin/env python3
"""
Dedicated test script for export and import features of the Global Digital Bank system.
Tests F18: Export Accounts to File and F24: Import Accounts from File.
"""

import sys
import os
import csv
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.services.banking_services import BankingService

def test_export_accounts_to_file():
    """Test exporting accounts to a CSV file."""
    print("Testing export_accounts_to_file...")

    bank = BankingService()

    # Create some test accounts
    acc1, msg = bank.create_account("Alice Johnson", 30, "Savings", 1500)
    acc2, msg = bank.create_account("Bob Smith", 25, "Current", 2000)
    acc3, msg = bank.create_account("Charlie Davis", 40, "Savings", 3000)
    acc4, msg = bank.create_account("Diana Evans", 28, "Current", 1200)
    acc5, msg = bank.create_account("Edward Foster", 35, "Savings", 2500)

    if not acc1 or not acc2:
        print("Failed to create test accounts")
        return False

    # Export accounts
    ok, msg = bank.export_accounts_to_file("test_export_dedicated.csv")
    if not ok:
        print(f"Export failed: {msg}")
        return False

    print(f"Export successful: {msg}")

    # Verify the file was created and has correct content
    if not os.path.exists("test_export_dedicated.csv"):
        print("Export file not found")
        return False

    with open("test_export_dedicated.csv", "r") as f:
        lines = f.readlines()

    if len(lines) < 3:  # Header + at least 2 accounts
        print("Export file has insufficient data")
        return False

    print(f"Exported {len(lines) - 1} accounts")  # Minus header
    return True

def test_import_accounts_from_file():
    """Test importing accounts from a CSV file."""
    print("Testing import_accounts_from_file...")

    bank = BankingService()

    # First, export to create a file to import
    ok, msg = bank.export_accounts_to_file("test_import_source.csv")
    if not ok:
        print(f"Failed to create source file: {msg}")
        return False

    # Clear existing accounts for clean import test
    bank.accounts.clear()
    bank.next_account_number = BankingService.START_ACCOUNT_NO

    # Import accounts
    ok, msg = bank.import_accounts_from_file("test_import_source.csv")
    if not ok:
        print(f"Import failed: {msg}")
        return False

    print(f"Import successful: {msg}")

    # Verify accounts were imported
    if not bank.accounts:
        print("No accounts imported")
        return False

    print(f"Imported {len(bank.accounts)} accounts")
    return True

def test_import_invalid_file():
    """Test importing from a non-existent or invalid file."""
    print("Testing import from invalid file...")

    bank = BankingService()

    # Test non-existent file
    ok, msg = bank.import_accounts_from_file("non_existent_file.csv")
    if ok:
        print("Import should have failed for non-existent file")
        return False
    print(f"Correctly failed for non-existent file: {msg}")

    # Test invalid CSV file (create one with wrong format)
    with open("invalid_test.csv", "w") as f:
        f.write("invalid,header\n")
        f.write("data,without,enough,fields\n")

    ok, msg = bank.import_accounts_from_file("invalid_test.csv")
    if not ok:
        print(f"Import correctly failed for invalid file: {msg}")
    else:
        print("Import should have failed for invalid file")

    # Clean up
    os.remove("invalid_test.csv")
    return True

def test_round_trip_export_import():
    """Test exporting and then importing accounts (round-trip)."""
    print("Testing round-trip export and import...")

    bank = BankingService()

    # Create test accounts
    acc1, msg = bank.create_account("Charlie Brown", 35, "Savings", 2500)
    acc2, msg = bank.create_account("Diana Prince", 28, "Current", 3000)

    if not acc1 or not acc2:
        print("Failed to create test accounts")
        return False

    # Export
    ok, msg = bank.export_accounts_to_file("round_trip_test.csv")
    if not ok:
        print(f"Export failed: {msg}")
        return False

    # Clear accounts
    original_accounts = bank.accounts.copy()
    bank.accounts.clear()
    bank.next_account_number = BankingService.START_ACCOUNT_NO

    # Import
    ok, msg = bank.import_accounts_from_file("round_trip_test.csv")
    if not ok:
        print(f"Import failed: {msg}")
        return False

    # Verify round-trip
    if len(bank.accounts) != len(original_accounts):
        print("Account count mismatch after round-trip")
        return False

    for acc_no, acc in bank.accounts.items():
        if acc_no not in original_accounts:
            print(f"Extra account {acc_no} after import")
            return False
        orig_acc = original_accounts[acc_no]
        if (acc.name != orig_acc.name or
            acc.age != orig_acc.age or
            acc.balance != orig_acc.balance or
            acc.account_type != orig_acc.account_type):
            print(f"Account {acc_no} data mismatch after round-trip")
            return False

    print("Round-trip test successful")
    return True

def cleanup_test_files():
    """Clean up test files created during testing."""
    test_files = ["test_export_dedicated.csv", "test_import_source.csv", "round_trip_test.csv"]
    for file in test_files:
        if os.path.exists(file):
            os.remove(file)
    print("Cleaned up test files")

def main():
    print("Starting dedicated testing of export and import features...\n")

    tests = [
        test_export_accounts_to_file,
        test_import_accounts_from_file,
        test_import_invalid_file,
        test_round_trip_export_import
    ]

    passed = 0
    for test in tests:
        try:
            if test():
                passed += 1
                print("✓ PASSED\n")
            else:
                print("✗ FAILED\n")
        except Exception as e:
            print(f"✗ ERROR: {e}\n")

    print(f"Tests completed: {passed}/{len(tests)} passed")

    # Clean up
    cleanup_test_files()

if __name__ == "__main__":
    main()
