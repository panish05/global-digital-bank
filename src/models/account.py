class Account:
    MIN_BALANCE = {"Savings": 500, "Current": 1000}
    INTEREST_RATE = {"Savings": 5.0, "Current": 6.0}
    MAX_SINGLE_DEPOSIT = 100000.0

    def __init__(self,
                 account_number,
                 name,
                 age,
                 account_type,
                 balance = 0.0,
                 status = "Active",
                 pin = None,
                 daily_transactions = None):

        self.account_number = int(account_number)
        self.name = name.strip()
        self.age = int(age)
        self.account_type = account_type.title()
        if self.account_type not in Account.MIN_BALANCE:
            raise ValueError(f"Invalid account type: {self.account_type}")
        self.balance = float(balance)
        self.status = status
        self.pin = pin
        self.daily_transactions = daily_transactions if daily_transactions else {}

    def deposit(self, amount):
        try:
            amount = float(amount)
        except (TypeError, ValueError):
            return False, "Invalid Amount"
        
        if self.status != "Active":
            return False, "Account is inactive"

        if amount <= 0:
            return False, "Deposit must be positive"
        if amount >  Account.MAX_SINGLE_DEPOSIT:
            return False, f"Deposit exceeds single-deposit limit {Account.MAX_SINGLE_DEPOSIT}"
        
        self.balance += amount

        return True, f"Deposit Successful.\nNew Balance: {self.balance}"
    

    def withdraw(self, amount):
        try:
            amount = float(amount)
        except (TypeError, ValueError):
            return False, "Invalid Amount"
        
        if self.status != "Active":
            return False, "Account is inactive"
        if amount <= 0:
            return False, "Withdrawal must be positive"
        
        min_required = Account.MIN_BALANCE[self.account_type]
        if self.balance - amount < min_required:
            return False, f"Insufficient funds. Minimum required balance for {self.account_type}: {min_required}"

        self.balance -= amount
        return True, f"Withdrawal successful.\nNew Balance: {self.balance}"
    

    def to_dict(self):
        return {
            "account_number": self.account_number,
            "name": self.name,
            "age": self.age,
            "balance": self.balance,
            "account_type": self.account_type,
            "status": self.status,
            "pin": self.pin if self.pin else "", 
        }
    
    def upgrade_account_type(self, new_account_type):
        """
        Upgrade or change the account type to new_account_type.
        Validates if the new type is valid and if balance meets minimum requirements.
        """
        new_account_type = new_account_type.title()
        if new_account_type not in Account.MIN_BALANCE:
            return False, f"Invalid account type: {new_account_type}. Choose from {list(Account.MIN_BALANCE.keys())}"

        if self.account_type == new_account_type:
            return False, f"Account is already of type {new_account_type}"

        min_required = Account.MIN_BALANCE[new_account_type]
        if float(self.balance) < float(min_required):
            return False, f"Insufficient balance for {new_account_type}. Minimum required: {min_required}"

        self.account_type = new_account_type
        return True, f"Account type upgraded to {new_account_type} successfully"

    def reopen_account(self):
        """
        Reopen a closed account by setting status to Active.
        """
        if self.status == "Active":
            return False, "Account is already active"

        self.status = "Active"
        return True, "Account reopened successfully"

    def set_pin(self, new_pin):
        """Set a new PIN for the account."""
        if not isinstance(new_pin, str) or not new_pin.isdigit() or len(new_pin) != 4:
            return False, "PIN must be a 4-digit number"
        self.pin = new_pin
        return True, "PIN set successfully"

    def verify_pin(self, entered_pin):
        """Verify the entered PIN against the account's PIN."""
        if not self.pin:
            return False, "No PIN set for this account"
        return self.pin == entered_pin, "PIN verification " + ("successful" if self.pin == entered_pin else "failed")

    def check_daily_limit(self, amount, limit=50000.0):
        """Check if the transaction amount exceeds the daily limit."""
        from datetime import date
        today = str(date.today())
        current_total = self.daily_transactions.get(today, 0.0)
        if current_total + amount > limit:
            return False, f"Daily transaction limit of {limit} exceeded. Current: {current_total}, Requested: {amount}"
        return True, "Within daily limit"

    def update_daily_transaction(self, amount):
        """Update the daily transaction total."""
        from datetime import date
        today = str(date.today())
        self.daily_transactions[today] = self.daily_transactions.get(today, 0.0) + amount

    def __str__(self):
        return f"[{self.account_number}] {self.name} ({self.account_type}) - Balance: {self.balance} - {self.status}"
