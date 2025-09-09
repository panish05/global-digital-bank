from .services.banking_services import BankingService

def main():
    bank = BankingService()
    print("Welcome to GlobalDigital Bank")

    while True:
        print("\n--- Main Menu ---")
        print("1) Create Account")
        print("2) Deposit")
        print("3) Withdraw")
        print("4) Balance Inquiry")
        print("5) Close Account")
        print("6) New Banking Features")
        print("7) Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            name = input("Enter Name: ")
            age = input("Enter age: ")
            acc_type = input("Enter account type (Savings/Current): ")
            initial = input("Initial Deposit amount: ")
            acc, msg = bank.create_account(name, age, acc_type, initial)
            print(msg)
            if acc:
                print(acc)

        elif choice == "2":
            acc_no = input("Enter account number: ")
            amount = input("Enter amount to deposit: ")
            acc = bank.get_account(acc_no)
            pin = None
            if acc and acc.pin:
                pin = input("Enter PIN: ")
            ok, msg = bank.deposit(acc_no, amount, pin)
            print(msg)

        elif choice == "3":
            acc_no = input("Enter your account number: ")
            amount = input("Enter amount to withdraw: ")
            acc = bank.get_account(acc_no)
            pin = None
            if acc and acc.pin:
                pin = input("Enter PIN: ")
            ok, msg = bank.withdraw(acc_no, amount, pin)
            print(msg)

        elif choice == "4":
            acc_no = input("Enter Account Number: ")
            acc, msg = bank.balance_inquiry(acc_no)
            print(acc if acc else msg)

        elif choice == "5":
            acc_no = input("Enter account number to close: ")
            ok, msg = bank.close_account(acc_no)
            print(msg)

        elif choice == "6":
            while True:
                print("\n--- New Banking Features ---")
                print("1) List All Active Accounts")
                print("2) Search account by customer name")
                print("3) List All Closed Accounts")
                print("4) Upgrade Account Type")
                print("5) Reopen Closed Account")
                print("6) Simple Interest Calculator")
                print("7) Daily Transaction Limit Check")
                print("8) Transfer Funds")
                print("9) Transaction History Viewer")
                print("10) Average Balance Calculator")
                print("11) Youngest Account Holder")
                print("12) Oldest Account Holder")
                print("13) Top N Accounts by Balance")
                print("14) Set/Update PIN")
                print("15) Export Accounts to File")
                print("16) Rename Account Holder")
                print("17) Count Active Accounts")
                print("18) Delete All Accounts (Admin Only)")
                print("19) Import Accounts from File")
                print("20) Back to Main Menu")

                sub_choice = input("Enter Choice: ")

                if sub_choice == "1":
                    accounts = bank.list_active_accounts()
                    if accounts:
                        print("Active accounts:")
                        for acc in accounts:
                            print(acc)
                    else:
                        print("No active accounts found.")

                elif sub_choice == "2":
                    name = input("Enter customer name to search: ")
                    results = bank.search_accounts_by_name(name)
                    if results:
                        print(f"Found {len(results)} matching account(s):")
                        for acc in results:
                            print(acc)
                    else:
                        print("No accounts found matching that name.")

                elif sub_choice == "3":
                    closed_accounts = bank.list_closed_accounts()
                    if closed_accounts:
                        print("Closed accounts:")
                        for acc in closed_accounts:
                            print(acc)
                    else:
                        print("No closed accounts found.")

                elif sub_choice == "4":
                    # Upgrade account type feature
                    acc_no = input("Enter account number to upgrade: ")
                    new_type = input("Enter new account type (Savings/Current): ")
                    ok, msg = bank.upgrade_account_type(acc_no, new_type)
                    print(msg)

                elif sub_choice == "5":
                    # Reopen closed account feature
                    acc_no = input("Enter account number to reopen: ")
                    ok, msg = bank.reopen_account(acc_no)
                    print(msg)

                elif sub_choice == "6":
                    acc_no = input("Enter account number: ")
                    rate = input("Enter interest rate (%): ")
                    time_years = input("Enter time in years: ")
                    ok, result = bank.calculate_simple_interest(acc_no, rate, time_years)
                    if ok:
                        print(f"Simple Interest: {result:.2f}")
                    else:
                        print(result)

                elif sub_choice == "7":
                    acc_no = input("Enter account number: ")
                    amount = input("Enter transaction amount: ")
                    ok, msg = bank.check_daily_transaction_limit(acc_no, amount)
                    print(msg)

                elif sub_choice == "8":
                    from_acc = input("Enter source account number: ")
                    to_acc = input("Enter destination account number: ")
                    amount = input("Enter amount to transfer: ")
                    acc = bank.get_account(from_acc)
                    pin = None
                    if acc and acc.pin:
                        pin = input("Enter PIN: ")
                    ok, msg = bank.transfer_funds(from_acc, to_acc, amount, pin)
                    print(msg)

                elif sub_choice == "9":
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

                elif sub_choice == "10":
                    ok, avg = bank.calculate_average_balance()
                    if ok:
                        print(f"Average Balance: {avg:.2f}")
                    else:
                        print(avg)

                elif sub_choice == "11":
                    ok, youngest = bank.get_youngest_account_holder()
                    if ok:
                        print("Youngest Account Holder:")
                        print(youngest)
                    else:
                        print(youngest)

                elif sub_choice == "12":
                    ok, oldest = bank.get_oldest_account_holder()
                    if ok:
                        print("Oldest Account Holder:")
                        print(oldest)
                    else:
                        print(oldest)

                elif sub_choice == "13":
                    n = input("Enter number of top accounts to display: ")
                    ok, top_accounts = bank.get_top_n_accounts_by_balance(n)
                    if ok:
                        print(f"Top {n} Accounts by Balance:")
                        for acc in top_accounts:
                            print(acc)
                    else:
                        print(top_accounts)

                elif sub_choice == "14":
                    acc_no = input("Enter account number: ")
                    new_pin = input("Enter new 4-digit PIN: ")
                    ok, msg = bank.set_account_pin(acc_no, new_pin)
                    print(msg)

                elif sub_choice == "15":
                    filename = input("Enter filename to export accounts (default: accounts_export.csv): ")
                    if not filename.strip():
                        filename = "accounts_export.csv"
                    ok, msg = bank.export_accounts_to_file(filename)
                    print(msg)

                elif sub_choice == "16":
                    acc_no = input("Enter account number: ")
                    new_name = input("Enter new account holder name: ")
                    ok, msg = bank.rename_account_holder(acc_no, new_name)
                    print(msg)

                elif sub_choice == "17":
                    count = bank.count_active_accounts()
                    print(f"Total Active Accounts: {count}")

                elif sub_choice == "18":
                    admin_pass = input("Enter admin password to delete all accounts: ")
                    ok, msg = bank.delete_all_accounts(admin_pass)
                    print(msg)

                elif sub_choice == "19":
                    filename = input("Enter filename to import accounts (default: accounts_import.csv): ")
                    if not filename.strip():
                        filename = "accounts_import.csv"
                    ok, msg = bank.import_accounts_from_file(filename)
                    print(msg)

                elif sub_choice == "20":
                    break

                else:
                    print("Invalid Choice.\n Try Again!!")

        elif choice == "7":
            print("Thank you for visiting GlobalDigital Bank")
            break

        else:
            print("Invalid Choice.\n Try Again!!")

if __name__ == "__main__":
    main()
        
            