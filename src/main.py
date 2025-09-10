from .services.banking_services import BankingService

def main():
    bank = BankingService()
    print("Welcome to GlobalDigital Bank")

    while True:
        print("\n--- Global Digital Bank Main Menu ---")
        print("1) User Features")
        print("2) Admin Features")
        print("3) Exit")

        choice = input("\nEnter Choice (1-3): ")

        if choice == "1":
            while True:
                print("\n--- User Features ---")
                print("1) Create Account")
                print("2) Deposit")
                print("3) Withdraw")
                print("4) Balance Inquiry")
                print("5) Close Account")
                print("6) Upgrade Account Type")
                print("7) Reopen Closed Account")
                print("8) Simple Interest Calculator")
                print("9) Daily Transaction Limit Check")
                print("10) Transfer Funds")
                print("11) Transaction History Viewer")
                print("12) Update PIN")
                print("13) Rename Account Holder")
                print("14) Back to Main Menu")

                user_choice = input("\nEnter Choice (1-14): ")

                if user_choice == "1":
                    name = input("Enter Name: ")
                    age = input("Enter age: ")
                    acc_type = input("Enter account type (Savings/Current): ")
                    initial = input("Initial Deposit amount: ")
                    pin = input("Enter 4-digit PIN: ")
                    acc, msg = bank.create_account(name, age, acc_type, initial, pin)
                    print(msg)
                    if acc:
                        print(acc)

                elif user_choice == "2":
                    acc_no = input("Enter account number: ")
                    amount = input("Enter amount to deposit: ")
                    acc = bank.get_account(acc_no)
                    pin = None
                    if acc and acc.pin:
                        pin = input("Enter PIN: ")
                    ok, msg = bank.deposit(acc_no, amount, pin)
                    print(msg)

                elif user_choice == "3":
                    acc_no = input("Enter your account number: ")
                    amount = input("Enter amount to withdraw: ")
                    acc = bank.get_account(acc_no)
                    pin = None
                    if acc and acc.pin:
                        pin = input("Enter PIN: ")
                    ok, msg = bank.withdraw(acc_no, amount, pin)
                    print(msg)

                elif user_choice == "4":
                    acc_no = input("Enter Account Number: ")
                    acc, msg = bank.balance_inquiry(acc_no)
                    print(acc if acc else msg)

                elif user_choice == "5":
                    acc_no = input("Enter account number to close: ")
                    ok, msg = bank.close_account(acc_no)
                    print(msg)

                elif user_choice == "6":
                    acc_no = input("Enter account number to upgrade: ")
                    new_type = input("Enter new account type (Savings/Current): ")
                    ok, msg = bank.upgrade_account_type(acc_no, new_type)
                    print(msg)

                elif user_choice == "7":
                    acc_no = input("Enter account number to reopen: ")
                    ok, msg = bank.reopen_account(acc_no)
                    print(msg)

                elif user_choice == "8":
                    acc_no = input("Enter account number: ")
                    time_years = input("Enter time in years: ")
                    ok, result = bank.calculate_simple_interest(acc_no, time_years)
                    if ok:
                        print("Simple Interest Calculation:")
                        print(result)
                    else:
                        print(result)

                elif user_choice == "9":
                    acc_no = input("Enter account number: ")
                    ok, msg = bank.check_daily_transaction_limit(acc_no)
                    print(msg)

                elif user_choice == "10":
                    from_acc = input("Enter source account number: ")
                    to_acc = input("Enter destination account number: ")
                    amount = input("Enter amount to transfer: ")
                    acc = bank.get_account(from_acc)
                    pin = None
                    if acc and acc.pin:
                        pin = input("Enter PIN: ")
                    ok, msg = bank.transfer_funds(from_acc, to_acc, amount, pin)
                    print(msg)

                elif user_choice == "11":
                    acc_no = input("Enter account number: ")
                    ok, history = bank.get_transaction_history(acc_no)
                    if ok:
                        if history:
                            print("Transaction History:")
                            for line in history:
                                print(line)
                        else:
                            print("No transactions found.")
                    else:
                        print(history)

                elif user_choice == "12":
                    acc_no = input("Enter account number: ")
                    new_pin = input("Enter new 4-digit PIN: ")
                    ok, msg = bank.set_account_pin(acc_no, new_pin)
                    print(msg)

                elif user_choice == "13":
                    acc_no = input("Enter account number: ")
                    new_name = input("Enter new account holder name: ")
                    ok, msg = bank.rename_account_holder(acc_no, new_name)
                    print(msg)

                elif user_choice == "14":
                    break

                else:
                    print("Invalid Choice.\n Try Again!!")

        elif choice == "2":
            while True:
                print("\n--- Admin Features ---")
                print("1) List All Active Accounts")
                print("2) Search Account by Customer Name")
                print("3) List All Closed Accounts")
                print("4) Average Balance Calculator")
                print("5) Youngest Account Holder")
                print("6) Oldest Account Holder")
                print("7) Top N Accounts by Balance")
                print("8) Count Active Accounts")
                print("9) Export Accounts to File")
                print("10) Delete All Accounts (Admin Only)")
                print("11) Import Accounts from File")
                print("12) Back to Main Menu")

                admin_choice = input("\nEnter Choice (1-12): ")

                if admin_choice == "1":
                    accounts = bank.list_active_accounts()
                    if accounts:
                        print("Active accounts:")
                        for acc in accounts:
                            print(acc)
                    else:
                        print("No active accounts found.")

                elif admin_choice == "2":
                    name = input("Enter customer name to search: ")
                    results = bank.search_accounts_by_name(name)
                    if results:
                        print(f"Found {len(results)} matching account(s):")
                        for acc in results:
                            print(acc)
                    else:
                        print("No accounts found matching that name.")

                elif admin_choice == "3":
                    closed_accounts = bank.list_closed_accounts()
                    if closed_accounts:
                        print("Closed accounts:")
                        for acc in closed_accounts:
                            print(acc)
                    else:
                        print("No closed accounts found.")

                elif admin_choice == "4":
                    ok, avg = bank.calculate_average_balance()
                    if ok:
                        print(f"Average Balance: {avg:.2f}")
                    else:
                        print(avg)

                elif admin_choice == "5":
                    ok, details = bank.get_youngest_account_holder()
                    if ok:
                        print("Youngest Account Holder:")
                        print(details)
                    else:
                        print(details)

                elif admin_choice == "6":
                    ok, details = bank.get_oldest_account_holder()
                    if ok:
                        print("Oldest Account Holder:")
                        print(details)
                    else:
                        print(details)

                elif admin_choice == "7":
                    n = input("Enter number of top accounts to display: ")
                    ok, top_accounts = bank.get_top_n_accounts_by_balance(n)
                    if ok:
                        print(f"Top {n} Accounts by Balance:")
                        for acc in top_accounts:
                            print(acc)
                    else:
                        print(top_accounts)

                elif admin_choice == "8":
                    count = bank.count_active_accounts()
                    print(f"Total Active Accounts: {count}")

                elif admin_choice == "9":
                    filename = input("Enter filename to export accounts (default: accounts_export.csv): ")
                    if not filename.strip():
                        filename = "accounts_export.csv"
                    ok, msg = bank.export_accounts_to_file(filename)
                    print(msg)

                elif admin_choice == "10":
                    admin_pass = input("Enter admin password to delete all accounts: ")
                    ok, msg = bank.delete_all_accounts(admin_pass)
                    print(msg)

                elif admin_choice == "11":
                    filename = input("Enter filename to import accounts (default: accounts_import.csv): ")
                    if not filename.strip():
                        filename = "accounts_import.csv"
                    ok, msg = bank.import_accounts_from_file(filename)
                    print(msg)

                elif admin_choice == "12":
                    break

                else:
                    print("Invalid Choice.\n Try Again!!")

        elif choice == "3":
            print("Thank you for visiting GlobalDigital Bank")
            break

        else:
            print("Invalid Choice.\n Try Again!!")

if __name__ == "__main__":
    main()
        
            