# This is the "service layer"
# It acts as the middle layer between  the Account model (business rules)
# and file_manager utilities (storage and logging).
from ..models.account import Account
from ..utils.file_manager import load_accounts, save_accounts, log_transaction, log_deposit_withdrawal

class BankingService:
    START_ACCOUNT_NO = 1001

    def __init__(self):
        # load accounts from file on starup
        self.accounts = load_accounts()
        if self.accounts:
            # if account exist, continue from the max account number
            self.next_account_number = max(self.accounts.keys()) + 1 # 1001, 1002, 1003 , 1004
        else :
            # otherwise,start fresh from 1001
            self.next_account_number = BankingService.START_ACCOUNT_NO

    def calculate_simple_interest(self, account_number, time_years):
        """F9: Calculate simple interest on balance at account-specific rate."""
        acc = self.get_account(account_number)
        if not acc:
            return False, "Account not found"
        try:
            time_years = float(time_years)
        except ValueError:
            return False, "Invalid time"
        rate = Account.INTEREST_RATE[acc.account_type]
        interest = (acc.balance * rate * time_years) / 100
        # Format time period to always show one decimal place
        time_display = f"{time_years:.1f}"
        details = f"Account Type: {acc.account_type}\nInterest Rate: {rate}%\nPrincipal Amount: ₹{acc.balance:.2f}\nTime Period: {time_display} years\nSimple Interest: ₹{interest:.2f}"
        return True, details

    def check_daily_transaction_limit(self, account_number):
        """F10: Display remaining daily transaction limit for the account."""
        acc = self.get_account(account_number)
        if not acc:
            return False, "Account not found"
        from datetime import date
        today = str(date.today())
        current_total = acc.daily_transactions.get(today, 0.0)
        limit = 50000.0
        remaining = limit - current_total
        return True, f"Daily transaction limit: ₹{limit}\nCurrent usage today: ₹{current_total}\nRemaining limit: ₹{remaining}"

    def transfer_funds(self, from_account_no, to_account_no, amount, pin=None):
        """F11: Transfer amount from one account to another with optional PIN check."""
        from_acc = self.get_account(from_account_no)
        to_acc = self.get_account(to_account_no)
        if not from_acc:
            return False, "Source account not found"
        if not to_acc:
            return False, "Destination account not found"
        if from_acc.status != "Active" or to_acc.status != "Active":
            return False, "One or both accounts are not active"
        try:
            amount = float(amount)
        except ValueError:
            return False, "Invalid amount"
        if amount <= 0:
            return False, "Transfer amount must be positive"
        # PIN verification if set
        if from_acc.pin:
            if not pin:
                return False, "PIN required for transfer"
            verified, msg = from_acc.verify_pin(pin)
            if not verified:
                return False, "Invalid PIN"
        # Check daily limit
        ok, msg = from_acc.check_daily_limit(amount)
        if not ok:
            return False, msg
        # Withdraw from source
        ok, msg = from_acc.withdraw(amount)
        if not ok:
            return False, msg
        # Deposit to destination
        ok, msg = to_acc.deposit(amount)
        if not ok:
            # Rollback withdrawal
            from_acc.deposit(amount)
            return False, "Failed to deposit to destination account"
        # Update daily transaction
        from_acc.update_daily_transaction(amount)
        # Log transfer as two transactions
        log_transaction(from_acc.account_number, "TRANSFER_OUT", amount, from_acc.balance)
        log_transaction(to_acc.account_number, "TRANSFER_IN", amount, to_acc.balance)
        self.save_to_disk()
        return True, "Transfer successful"

    def get_transaction_history(self, account_number):
        """F12: Show all past transactions for a given account."""
        acc = self.get_account(account_number)
        if not acc:
            return False, "Account not found"
        try:
            with open("transactions.log", "r") as f:
                lines = f.readlines()
        except FileNotFoundError:
            return True, []
        history = []
        for line in lines:
            if f"| {account_number} |" in line:
                history.append(line.strip())
        return True, history

    def calculate_average_balance(self):
        """F13: Calculate average balance across all accounts."""
        if not self.accounts:
            return False, "No accounts available"
        total = sum(acc.balance for acc in self.accounts.values())
        avg = total / len(self.accounts)
        return True, avg

    def get_youngest_account_holder(self):
        """F14: Display details of youngest customer."""
        active_accounts = [acc for acc in self.accounts.values() if acc.status == "Active"]
        if not active_accounts:
            return False, "No active accounts available"
        youngest = min(active_accounts, key=lambda acc: acc.age)
        details = f"Account Number: {youngest.account_number}\nName: {youngest.name}\nAge: {youngest.age}\nAccount Type: {youngest.account_type}\nBalance: {youngest.balance:.2f}\nStatus: {youngest.status}"
        return True, details

    def get_oldest_account_holder(self):
        """F15: Display details of oldest customer."""
        active_accounts = [acc for acc in self.accounts.values() if acc.status == "Active"]
        if not active_accounts:
            return False, "No active accounts available"
        oldest = max(active_accounts, key=lambda acc: acc.age)
        details = f"Account Number: {oldest.account_number}\nName: {oldest.name}\nAge: {oldest.age}\nAccount Type: {oldest.account_type}\nBalance: {oldest.balance:.2f}\nStatus: {oldest.status}"
        return True, details

    def get_top_n_accounts_by_balance(self, n):
        """F16: Display accounts sorted by balance."""
        try:
            n = int(n)
        except ValueError:
            return False, "Invalid number"
        sorted_accounts = sorted(self.accounts.values(), key=lambda acc: acc.balance, reverse=True)
        return True, sorted_accounts[:n]

    def set_account_pin(self, account_number, new_pin):
        """F17: Set or update PIN for an account."""
        acc = self.get_account(account_number)
        if not acc:
            return False, "Account not found"
        ok, msg = acc.set_pin(new_pin)
        if ok:
            self.save_to_disk()
        return ok, msg

    def export_accounts_to_file(self, filename="accounts_export.csv"):
        """F18: Export all account data into a CSV file."""
        try:
            with open(filename, "w") as f:
                f.write("account_number,name,age,balance,account_type,status,pin\n")
                for acc in self.accounts.values():
                    d = acc.to_dict()
                    line = f"{d['account_number']},{d['name']},{d['age']},{d['balance']},{d['account_type']},{d['status']},{d['pin']}\n"
                    f.write(line)
            return True, f"Accounts exported to {filename}"
        except Exception as e:
            return False, f"Failed to export accounts: {str(e)}"

    def rename_account_holder(self, account_number, new_name):
        """F20: Allow changing customer's name."""
        acc = self.get_account(account_number)
        if not acc:
            return False, "Account not found"
        if not new_name.strip():
            return False, "Name cannot be empty"
        acc.name = new_name.strip()
        self.save_to_disk()
        return True, "Account holder name updated"

    def count_active_accounts(self):
        """F21: Count total number of active accounts."""
        count = sum(1 for acc in self.accounts.values() if acc.status == "Active")
        return count

    def delete_all_accounts(self, admin_password):
        """F22: Admin-only: clear all data."""
        # For simplicity, assume admin_password is 'admin123'
        if admin_password != "admin123":
            return False, "Invalid admin password"
        self.accounts.clear()
        self.next_account_number = BankingService.START_ACCOUNT_NO
        self.save_to_disk()
        return True, "All accounts deleted"

    def exit_system(self):
        """F23: System exit with autosave."""
        self.save_to_disk()
        return True, "System exited and data saved"

    def import_accounts_from_file(self, filename="accounts_import.csv"):
        """F24: Load extra accounts from a CSV file."""
        import csv
        try:
            with open(filename, "r") as f:
                reader = csv.DictReader(f)
                count = 0
                for row in reader:
                    try:
                        acc_no = int(row["account_number"])
                        if acc_no in self.accounts:
                            continue  # skip duplicates
                        acc = Account(
                            account_number=acc_no,
                            name=row["name"],
                            age=int(row["age"]),
                            account_type=row["account_type"],
                            balance=float(row["balance"]),
                            status=row["status"],
                            pin=row["pin"] if row["pin"] else None
                        )
                        self.accounts[acc_no] = acc
                        count += 1
                    except Exception:
                        continue
            self.save_to_disk()
            return True, f"Imported {count} accounts from {filename}"
        except FileNotFoundError:
            return False, f"File {filename} not found"
 
   
    def save_to_disk(self):
        #save all accounts to persistent storage(CSV files)
        save_accounts(self.accounts)
 
 
    def create_account(self, name, age, account_type, initial_deposit=0, pin=None):
        # ---- Basic Validation Checks ----
        if not name.strip():
            return None, "Name cannot be empty"

        if int(age) < 18:
            return None, "Age must be 18 or above"


        # Normalize account type (capitalize first letter)
        account_type = account_type.title()
        if account_type not in Account.MIN_BALANCE:
            # check if account type is valid
            return None , f"Invalid Account type. Choose from {list(Account.MIN_BALANCE.keys())}"
        min_req = Account.MIN_BALANCE[account_type]

        if float(initial_deposit) < min_req:
            return None, f"Initial deposit must be at least {min_req}"

        # PIN validation (optional)
        if pin is not None and (not isinstance(pin, str) or not pin.isdigit() or len(pin) != 4):
            return None, "PIN must be a 4-digit number"

        acc_no = self.next_account_number
        acc = Account(acc_no, name, age, account_type, balance=float(initial_deposit), pin=pin)
        self.accounts[acc_no] = acc
        # 1001, 10002, 1003
        self.next_account_number += 1


        log_transaction(acc_no, "CREATE", initial_deposit, acc.balance)
        self.save_to_disk()
        return acc, "Account created successfully"
   
 
    def get_account(self, account_number):
        return self.accounts.get(int(account_number))
   
 
    def deposit(self,account_number, amount, pin=None):
        acc = self.get_account(account_number)
        if not acc:
            return False, "Account not Found"
        if acc.status != "Active":
            return False , "Account is not Active"

        amount = float(amount)
        # PIN verification if set
        if acc.pin:
            if not pin:
                return False, "PIN required for deposit"
            verified, msg = acc.verify_pin(pin)
            if not verified:
                return False, "Invalid PIN"
        # Check daily limit
        ok, msg = acc.check_daily_limit(amount)
        if not ok:
            return False, msg
        ok, msg = acc.deposit(amount)
        if ok:
            acc.update_daily_transaction(amount)
            log_deposit_withdrawal(acc.account_number, "DEPOSIT", amount, acc.balance)
            self.save_to_disk()
        return ok, msg
   
    def withdraw(self, account_number, amount, pin=None):
        acc = self.get_account(account_number)
        if not acc:
            return False, "Account not Found"
        if acc.status != "Active":
            return False , "Account is not Active"

        amount = float(amount)
        # PIN verification if set
        if acc.pin:
            if not pin:
                return False, "PIN required for withdrawal"
            verified, msg = acc.verify_pin(pin)
            if not verified:
                return False, "Invalid PIN"
        # Check daily limit
        ok, msg = acc.check_daily_limit(amount)
        if not ok:
            return False, msg
        ok, msg = acc.withdraw(amount)
        if ok:
            acc.update_daily_transaction(amount)
            log_deposit_withdrawal(acc.account_number, "WITHDRAW", amount, acc.balance)
            self.save_to_disk()
        return ok, msg
   
    def balance_inquiry(self, account_number):
        acc = self.get_account(account_number)
        if not acc:
            return False, "Account not Found"
        return acc, f"Balance: {acc.balance: .2f}"
   
    def close_account(self, account_number):
         acc = self.get_account(account_number)
         if not acc:
            return False, "Account not Found"

         acc.status = "Inactive"
         log_transaction(acc.account_number, "CLOSE" , None, acc.balance)
         self.save_to_disk()
         return True , "Account closed succesfully"

    def search_accounts_by_name(self, name):
        """
        Search for accounts by customer name (case insensitive, partial match).
        Returns a list of matching accounts.
        """
        name_lower = name.lower()
        matching_accounts = []
        for acc in self.accounts.values():
            if name_lower in acc.name.lower():
                matching_accounts.append(acc)
        return matching_accounts

    def list_active_accounts(self):
        """
        List all active accounts.
        Returns a list of active Account objects.
        """
        active_accounts = []
        for acc in self.accounts.values():
            if acc.status == "Active":
                active_accounts.append(acc)
        return active_accounts

    def list_closed_accounts(self):
        """
        List all closed accounts.
        Returns a list of closed Account objects.
        """
        closed_accounts = []
        for acc in self.accounts.values():
            if acc.status == "Inactive":
                closed_accounts.append(acc)
        return closed_accounts

    def upgrade_account_type(self, account_number, new_account_type):
        acc = self.get_account(account_number)
        if not acc:
            return False, "Account not Found"
        if acc.status != "Active":
            return False, "Account is not Active"
        ok, msg = acc.upgrade_account_type(new_account_type)
        if ok:
            # Log the upgrade as a transaction type "UPGRADE"
            log_transaction(acc.account_number, "UPGRADE", None, acc.balance)
            self.save_to_disk()
        return ok, msg

    def reopen_account(self, account_number):
        acc = self.get_account(account_number)
        if not acc:
            return False, "Account not Found"
        if acc.status != "Inactive":
            return False, "Account is not closed"
        ok, msg = acc.reopen_account()
        if ok:
            # Log the reopen as a transaction type "REOPEN"
            log_transaction(acc.account_number, "REOPEN", None, acc.balance)
            self.save_to_disk()
        return ok, msg


    
    