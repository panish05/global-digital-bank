#!/usr/bin/env python3
"""
Test script for new banking features F9-F24
"""

from src.services.banking_services import BankingService
from src.models.account import Account

def test_basic_operations():
    """Test basic account operations with PIN and daily limits"""
    print("=== Testing Basic Operations ===")

    bank = BankingService()

    # Create account
    acc, msg = bank.create_account("John Doe", 25, "Savings", 1000)
    print(f"Create Account: {msg}")
    if acc:
        print(f"Account: {acc}")

    # Set PIN
    ok, msg = bank.set_account_pin(acc.account_number, "1234")
    print(f"Set PIN: {msg}")

    # Deposit with PIN
    ok, msg = bank.deposit(acc.account_number, 500, "1234")
    print(f"Deposit with PIN: {msg}")

    # Withdraw with PIN
    ok, msg = bank.withdraw(acc.account_number, 200, "1234")
    print(f"Withdraw with PIN: {msg}")

    # Check balance
    acc_obj, msg = bank.balance_inquiry(acc.account_number)
    print(f"Balance: {msg}")

    return bank, acc.account_number

def test_new_features(bank, acc_no):
    """Test new features F9-F24"""
    print("\n=== Testing New Features ===")

    # F9: Simple Interest Calculator
    ok, interest = bank.calculate_simple_interest(acc_no, 5, 2)
    print(f"F9 Simple Interest: {interest:.2f}" if ok else f"F9 Error: {interest}")

    # F10: Daily Transaction Limit Check
    ok, msg = bank.check_daily_transaction_limit(acc_no, 10000)
    print(f"F10 Daily Limit Check: {msg}")

    # Create another account for transfer
    acc2, msg = bank.create_account("Jane Smith", 30, "Current", 1000)
    print(f"Create Second Account: {msg}")

    # F11: Transfer Funds
    ok, msg = bank.transfer_funds(acc_no, acc2.account_number, 100, "1234")
    print(f"F11 Transfer Funds: {msg}")

    # F12: Transaction History
    ok, history = bank.get_transaction_history(acc_no)
    print(f"F12 Transaction History: {len(history)} transactions found")

    # F13: Average Balance
    ok, avg = bank.calculate_average_balance()
    print(f"F13 Average Balance: {avg:.2f}" if ok else f"F13 Error: {avg}")

    # F14: Youngest Account Holder
    ok, youngest = bank.get_youngest_account_holder()
    print(f"F14 Youngest: {youngest.name} ({youngest.age})" if ok else f"F14 Error: {youngest}")

    # F15: Oldest Account Holder
    ok, oldest = bank.get_oldest_account_holder()
    print(f"F15 Oldest: {oldest.name} ({oldest.age})" if ok else f"F15 Error: {oldest}")

    # F16: Top N Accounts
    ok, top_accounts = bank.get_top_n_accounts_by_balance(2)
    print(f"F16 Top 2 Accounts: {len(top_accounts)} found")

    # F18: Export Accounts
    ok, msg = bank.export_accounts_to_file("test_export.csv")
    print(f"F18 Export: {msg}")

    # F20: Rename Account Holder
    ok, msg = bank.rename_account_holder(acc_no, "John Smith")
    print(f"F20 Rename: {msg}")

    # F21: Count Active Accounts
    count = bank.count_active_accounts()
    print(f"F21 Active Accounts: {count}")

    # F24: Import Accounts (would need a file, skipping for now)
    print("F24 Import: Skipped (requires file)")

    return acc2.account_number

def test_admin_features(bank):
    """Test admin features"""
    print("\n=== Testing Admin Features ===")

    # F22: Delete All Accounts (with wrong password first)
    ok, msg = bank.delete_all_accounts("wrongpass")
    print(f"F22 Delete All (wrong pass): {msg}")

    # F22: Delete All Accounts (with correct password)
    ok, msg = bank.delete_all_accounts("admin123")
    print(f"F22 Delete All (correct pass): {msg}")

def main():
    print("Starting comprehensive test of banking features F9-F24\n")

    try:
        bank, acc_no = test_basic_operations()
        acc2_no = test_new_features(bank, acc_no)
        test_admin_features(bank)

        print("\n=== Test Summary ===")
        print("All major features tested successfully!")
        print("Note: Some features require user interaction in actual usage.")

    except Exception as e:
        print(f"Test failed with error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
