#!/usr/bin/env python3
"""
Test script for the search by name functionality
"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from src.services.banking_services import BankingService

def test_search_functionality():
    print("Testing Search by Name Functionality")
    print("=" * 40)

    bank = BankingService()

    # Create some test accounts
    print("Creating test accounts...")
    test_accounts = [
        ("John Doe", "25", "Savings", "1000"),
        ("Jane Smith", "30", "Current", "2000"),
        ("John Johnson", "28", "Savings", "1500"),
        ("Alice Brown", "35", "Current", "3000"),
        ("Bob Wilson", "22", "Savings", "500")
    ]

    created_accounts = []
    for name, age, acc_type, deposit in test_accounts:
        acc, msg = bank.create_account(name, age, acc_type, deposit)
        if acc:
            created_accounts.append(acc)
            print(f"✓ Created account for {name}: {acc.account_number}")
        else:
            print(f"✗ Failed to create account for {name}: {msg}")

    print(f"\nCreated {len(created_accounts)} test accounts")

    # Test search functionality
    print("\nTesting search functionality:")
    print("-" * 30)

    test_searches = [
        ("John", "Should find John Doe and John Johnson"),
        ("Jane", "Should find Jane Smith"),
        ("Alice", "Should find Alice Brown"),
        ("xyz", "Should find no matches"),
        ("", "Should find no matches (empty search)")
    ]

    for search_term, description in test_searches:
        print(f"\nSearch term: '{search_term}' - {description}")
        results = bank.search_accounts_by_name(search_term)
        if results:
            print(f"Found {len(results)} matching account(s):")
            for acc in results:
                print(f"  - {acc.name} (Account: {acc.account_number})")
        else:
            print("No accounts found matching that name.")

    print("\n" + "=" * 40)
    print("Search functionality test completed!")

if __name__ == "__main__":
    test_search_functionality()
