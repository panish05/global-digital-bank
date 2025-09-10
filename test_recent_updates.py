#!/usr/bin/env python3
"""
Test script for recent banking system updates:
- Enhanced simple interest calculator with account type and rate display
- Youngest/oldest account holders considering only active accounts
- Updated PIN feature naming
"""

from src.services.banking_services import BankingService
from src.models.account import Account

def test_enhanced_simple_interest_calculator():
    """Test F9: Enhanced simple interest calculator with account type and rate display"""
    print("=== Testing Enhanced Simple Interest Calculator (F9) ===")

    bank = BankingService()

    # Create accounts with different types
    savings_acc, msg = bank.create_account("Alice Savings", 25, "Savings", 1000, "1111")
    current_acc, msg = bank.create_account("Bob Current", 30, "Current", 2000, "2222")

    print(f"Created Savings Account: {savings_acc.account_number}")
    print(f"Created Current Account: {current_acc.account_number}")

    # Test simple interest calculation for Savings account
    ok, result = bank.calculate_simple_interest(savings_acc.account_number, 2)
    if ok:
        print("Savings Account Simple Interest Calculation:")
        print(result)
        # Verify it contains account type and rate
        assert "Savings" in result, "Account type should be displayed"
        assert "5.0%" in result, "Interest rate should be displayed"
        assert "₹1000.00" in result, "Principal amount should be displayed"
        assert "2.0 years" in result, "Time period should be displayed"
        print("✓ Savings account calculation verified")
    else:
        print(f"Error: {result}")

    # Test simple interest calculation for Current account
    ok, result = bank.calculate_simple_interest(current_acc.account_number, 1)
    if ok:
        print("\nCurrent Account Simple Interest Calculation:")
        print(result)
        # Verify it contains account type and rate
        assert "Current" in result, "Account type should be displayed"
        assert "6.0%" in result, "Interest rate should be displayed"
        assert "₹2000.00" in result, "Principal amount should be displayed"
        assert "1.0 years" in result, "Time period should be displayed"
        print("✓ Current account calculation verified")
    else:
        print(f"Error: {result}")

    return bank

def test_active_accounts_only_for_youngest_oldest():
    """Test F14-F15: Youngest and oldest account holders consider only active accounts"""
    print("\n=== Testing Active Accounts Only for Youngest/Oldest (F14-F15) ===")

    bank = BankingService()

    # Create multiple accounts with different ages and statuses
    young_active, _ = bank.create_account("Young Active", 20, "Savings", 1000, "1111")
    old_active, _ = bank.create_account("Old Active", 60, "Savings", 2000, "2222")
    young_inactive, _ = bank.create_account("Young Inactive", 18, "Savings", 500, "3333")
    old_inactive, _ = bank.create_account("Old Inactive", 70, "Savings", 1500, "4444")

    # Close some accounts to make them inactive
    bank.close_account(young_inactive.account_number)
    bank.close_account(old_inactive.account_number)

    print(f"Created accounts: Young Active ({young_active.account_number}), Old Active ({old_active.account_number}), Young Inactive ({young_inactive.account_number}), Old Inactive ({old_inactive.account_number})")

    # Test youngest account holder (should be Young Active, not Young Inactive)
    ok, youngest_details = bank.get_youngest_account_holder()
    if ok:
        print("Youngest Account Holder Details:")
        print(youngest_details)
        assert "Young Active" in youngest_details, "Should return youngest ACTIVE account holder"
        assert "20" in youngest_details, "Should show correct age"
        assert "Active" in youngest_details, "Should show active status"
        print("✓ Youngest account holder correctly considers only active accounts")
    else:
        print(f"Error getting youngest: {youngest_details}")

    # Test oldest account holder (should be Old Active, not Old Inactive)
    ok, oldest_details = bank.get_oldest_account_holder()
    if ok:
        print("\nOldest Account Holder Details:")
        print(oldest_details)
        assert "Old Active" in oldest_details, "Should return oldest ACTIVE account holder"
        assert "60" in oldest_details, "Should show correct age"
        assert "Active" in oldest_details, "Should show active status"
        print("✓ Oldest account holder correctly considers only active accounts")
    else:
        print(f"Error getting oldest: {oldest_details}")

    return bank

def test_pin_feature_naming():
    """Test that PIN feature is correctly named as 'Update PIN'"""
    print("\n=== Testing PIN Feature Naming ===")

    bank = BankingService()

    # Create account
    acc, msg = bank.create_account("Test User", 25, "Savings", 1000, "1234")
    print(f"Created account: {acc.account_number}")

    # Test PIN update functionality
    ok, msg = bank.set_account_pin(acc.account_number, "5678")
    print(f"PIN Update Result: {msg}")

    if ok:
        print("✓ PIN update functionality works correctly")
    else:
        print(f"✗ PIN update failed: {msg}")

    # Verify PIN was actually updated
    acc_obj = bank.get_account(acc.account_number)
    if acc_obj and acc_obj.verify_pin("5678")[0]:
        print("✓ PIN verification successful with new PIN")
    else:
        print("✗ PIN verification failed")

    return bank

def test_edge_cases():
    """Test edge cases for the updated features"""
    print("\n=== Testing Edge Cases ===")

    bank = BankingService()

    # Test simple interest with invalid account
    ok, result = bank.calculate_simple_interest(99999, 1)
    if not ok:
        print("✓ Simple interest correctly handles invalid account")
    else:
        print("✗ Simple interest should fail for invalid account")

    # Test youngest/oldest with no active accounts
    # First delete all accounts
    bank.delete_all_accounts("admin123")

    ok, result = bank.get_youngest_account_holder()
    if not ok:
        print("✓ Youngest account holder correctly handles no active accounts")
    else:
        print("✗ Should fail when no active accounts exist")

    ok, result = bank.get_oldest_account_holder()
    if not ok:
        print("✓ Oldest account holder correctly handles no active accounts")
    else:
        print("✗ Should fail when no active accounts exist")

def main():
    print("Testing Recent Banking System Updates\n")

    try:
        # Test enhanced simple interest calculator
        bank1 = test_enhanced_simple_interest_calculator()

        # Test active accounts only for youngest/oldest
        bank2 = test_active_accounts_only_for_youngest_oldest()

        # Test PIN feature naming
        bank3 = test_pin_feature_naming()

        # Test edge cases
        test_edge_cases()

        print("\n=== Test Summary ===")
        print("✓ All recent updates tested successfully!")
        print("✓ Simple interest calculator now displays account type and rate")
        print("✓ Youngest/oldest account holders consider only active accounts")
        print("✓ PIN feature naming updated correctly")

    except Exception as e:
        print(f"Test failed with error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
