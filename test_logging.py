#!/usr/bin/env python3
"""
Test script to verify that deposits and withdrawals are logged to separate files.
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.services.banking_services import BankingService

def test_separate_logging():
    print("Testing separate logging for deposits and withdrawals...")

    # Create a banking service instance
    bank = BankingService()

    # Create a test account
    print("\n1. Creating test account...")
    acc, msg = bank.create_account("Test User", "25", "Savings", "1000")
    if acc:
        print(f"Account created: {acc}")
        account_number = acc.account_number
    else:
        print(f"Failed to create account: {msg}")
        return

    # Perform a deposit
    print("\n2. Performing deposit...")
    ok, msg = bank.deposit(account_number, "500")
    print(f"Deposit result: {msg}")

    # Perform a withdrawal
    print("\n3. Performing withdrawal...")
    ok, msg = bank.withdraw(account_number, "200")
    print(f"Withdrawal result: {msg}")

    print("\n4. Checking log files...")

    # Check if deposits_withdrawals.log exists and contains the expected entries
    try:
        with open("deposits_withdrawals.log", "r") as f:
            dw_logs = f.readlines()
        print(f"Deposits/Withdrawals log file found with {len(dw_logs)} entries:")
        for log in dw_logs:
            print(f"  {log.strip()}")
    except FileNotFoundError:
        print("ERROR: deposits_withdrawals.log not found!")

    # Check if transactions.log exists and contains other transactions
    try:
        with open("transactions.log", "r") as f:
            tx_logs = f.readlines()
        print(f"\nGeneral transactions log file found with {len(tx_logs)} entries:")
        for log in tx_logs:
            print(f"  {log.strip()}")
    except FileNotFoundError:
        print("transactions.log not found (this may be expected if no other transactions)")

    print("\nTest completed!")

if __name__ == "__main__":
    test_separate_logging()
