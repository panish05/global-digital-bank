#!/usr/bin/env python3
"""
Thorough test script for the Global Digital Bank system.
Tests all major functions of the BankingService.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.services.banking_services import BankingService

def test_create_account():
    print("Testing create_account...")
    bank = BankingService()
    acc, msg = bank.create_account("John Doe", 25, "Savings", 1000)
    if acc:
        print(f"✓ Account created: {acc}")
        return acc.account_number
    else:
        print(f"✗ Failed to create account: {msg}")
        return None

def test_deposit(account_number):
    print("Testing deposit...")
    bank = BankingService()
    ok, msg = bank.deposit(account_number, 500)
    if ok:
        print(f"✓ Deposit successful: {msg}")
    else:
        print(f"✗ Deposit failed: {msg}")

def test_withdraw(account_number):
    print("Testing withdraw...")
    bank = BankingService()
    ok, msg = bank.withdraw(account_number, 200)
    if ok:
        print(f"✓ Withdrawal successful: {msg}")
    else:
        print(f"✗ Withdrawal failed: {msg}")

def test_balance_inquiry(account_number):
    print("Testing balance_inquiry...")
    bank = BankingService()
    acc, msg = bank.balance_inquiry(account_number)
    if acc:
        print(f"✓ Balance inquiry: {msg}")
    else:
        print(f"✗ Balance inquiry failed: {msg}")

def test_list_active_accounts():
    print("Testing list_active_accounts...")
    bank = BankingService()
    accounts = bank.list_active_accounts()
    print(f"✓ Found {len(accounts)} active accounts")
    for acc in accounts:
        print(f"  - {acc}")

def test_search_accounts_by_name():
    print("Testing search_accounts_by_name...")
    bank = BankingService()
    results = bank.search_accounts_by_name("John")
    print(f"✓ Found {len(results)} matching accounts")
    for acc in results:
        print(f"  - {acc}")

def test_calculate_simple_interest(account_number):
    print("Testing calculate_simple_interest...")
    bank = BankingService()
    ok, result = bank.calculate_simple_interest(account_number, 5, 2)
    if ok:
        print(f"✓ Simple interest: {result}")
    else:
        print(f"✗ Simple interest calculation failed: {result}")

def test_transfer_funds(account_number):
    print("Testing transfer_funds...")
    bank = BankingService()
    # Create another account for transfer
    acc2, msg = bank.create_account("Jane Smith", 30, "Current", 1500)
    if acc2:
        ok, msg = bank.transfer_funds(account_number, acc2.account_number, 100)
        if ok:
            print(f"✓ Transfer successful: {msg}")
        else:
            print(f"✗ Transfer failed: {msg}")
        return acc2.account_number
    return None

def test_get_transaction_history(account_number):
    print("Testing get_transaction_history...")
    bank = BankingService()
    ok, history = bank.get_transaction_history(account_number)
    if ok:
        print(f"✓ Transaction history retrieved: {len(history)} transactions")
        for line in history:
            print(f"  - {line}")
    else:
        print(f"✗ Transaction history failed: {history}")

def test_calculate_average_balance():
    print("Testing calculate_average_balance...")
    bank = BankingService()
    ok, avg = bank.calculate_average_balance()
    if ok:
        print(f"✓ Average balance: {avg}")
    else:
        print(f"✗ Average balance calculation failed: {avg}")

def test_get_youngest_account_holder():
    print("Testing get_youngest_account_holder...")
    bank = BankingService()
    ok, youngest = bank.get_youngest_account_holder()
    if ok:
        print(f"✓ Youngest account holder: {youngest}")
    else:
        print(f"✗ Youngest account holder failed: {youngest}")

def test_get_oldest_account_holder():
    print("Testing get_oldest_account_holder...")
    bank = BankingService()
    ok, oldest = bank.get_oldest_account_holder()
    if ok:
        print(f"✓ Oldest account holder: {oldest}")
    else:
        print(f"✗ Oldest account holder failed: {oldest}")

def test_get_top_n_accounts_by_balance():
    print("Testing get_top_n_accounts_by_balance...")
    bank = BankingService()
    ok, top_accounts = bank.get_top_n_accounts_by_balance(2)
    if ok:
        print(f"✓ Top accounts retrieved: {len(top_accounts)} accounts")
        for acc in top_accounts:
            print(f"  - {acc}")
    else:
        print(f"✗ Top accounts failed: {top_accounts}")

def test_set_account_pin(account_number):
    print("Testing set_account_pin...")
    bank = BankingService()
    ok, msg = bank.set_account_pin(account_number, "1234")
    if ok:
        print(f"✓ PIN set: {msg}")
    else:
        print(f"✗ PIN set failed: {msg}")

def test_count_active_accounts():
    print("Testing count_active_accounts...")
    bank = BankingService()
    count = bank.count_active_accounts()
    print(f"✓ Active accounts count: {count}")

def test_export_accounts_to_file():
    print("Testing export_accounts_to_file...")
    bank = BankingService()
    ok, msg = bank.export_accounts_to_file("test_export.csv")
    if ok:
        print(f"✓ Export successful: {msg}")
    else:
        print(f"✗ Export failed: {msg}")

def test_import_accounts_from_file():
    print("Testing import_accounts_from_file...")
    bank = BankingService()
    ok, msg = bank.import_accounts_from_file("test_export.csv")
    if ok:
        print(f"✓ Import successful: {msg}")
    else:
        print(f"✗ Import failed: {msg}")

def test_close_account(account_number):
    print("Testing close_account...")
    bank = BankingService()
    ok, msg = bank.close_account(account_number)
    if ok:
        print(f"✓ Account closed: {msg}")
    else:
        print(f"✗ Account close failed: {msg}")

def main():
    print("Starting thorough testing of Global Digital Bank system...\n")

    # Test account creation
    account_number = test_create_account()
    if not account_number:
        print("Cannot continue testing without an account")
        return

    # Test basic operations
    test_deposit(account_number)
    test_withdraw(account_number)
    test_balance_inquiry(account_number)

    # Test listing and searching
    test_list_active_accounts()
    test_search_accounts_by_name()

    # Test advanced features
    test_calculate_simple_interest(account_number)
    account2_number = test_transfer_funds(account_number)
    test_get_transaction_history(account_number)
    test_calculate_average_balance()
    test_get_youngest_account_holder()
    test_get_oldest_account_holder()
    test_get_top_n_accounts_by_balance()
    test_set_account_pin(account_number)
    test_count_active_accounts()
    test_export_accounts_to_file()
    test_import_accounts_from_file()

    # Test account closure
    test_close_account(account_number)

    print("\nThorough testing completed!")

if __name__ == "__main__":
    main()
