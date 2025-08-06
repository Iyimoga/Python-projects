import json
import datetime
import random
import string
from typing import Dict, List, Optional

class Transaction:
    """Represents a single bank transaction"""
    def __init__(self, transaction_id: str, account_number: str, transaction_type: str, 
                 amount: float, balance_after: float, description: str = ""):
        self.transaction_id = transaction_id
        self.account_number = account_number
        self.transaction_type = transaction_type  # 'deposit', 'withdrawal', 'transfer_in', 'transfer_out'
        self.amount = amount
        self.balance_after = balance_after
        self.description = description
        self.timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def to_dict(self):
        return {
            'transaction_id': self.transaction_id,
            'account_number': self.account_number,
            'transaction_type': self.transaction_type,
            'amount': self.amount,
            'balance_after': self.balance_after,
            'description': self.description,
            'timestamp': self.timestamp
        }
    
    @classmethod
    def from_dict(cls, data):
        transaction = cls(
            data['transaction_id'],
            data['account_number'],
            data['transaction_type'],
            data['amount'],
            data['balance_after'],
            data['description']
        )
        transaction.timestamp = data['timestamp']
        return transaction

class BankAccount:
    """Represents a bank account"""
    def __init__(self, account_number: str, account_holder: str, account_type: str = "Savings", 
                 initial_deposit: float = 0.0, pin: str = "1234"):
        self.account_number = account_number
        self.account_holder = account_holder
        self.account_type = account_type  # 'Savings', 'Checking', 'Business'
        self.balance = initial_deposit
        self.pin = pin
        self.is_active = True
        self.creation_date = datetime.datetime.now().strftime("%Y-%m-%d")
        self.last_activity = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transaction_history = []
        
        # Create initial deposit transaction if there's money
        if initial_deposit > 0:
            self.add_transaction("deposit", initial_deposit, "Initial deposit")
    
    def add_transaction(self, transaction_type: str, amount: float, description: str = ""):
        """Add a transaction to account history"""
        transaction_id = self.generate_transaction_id()
        transaction = Transaction(
            transaction_id, 
            self.account_number, 
            transaction_type, 
            amount, 
            self.balance, 
            description
        )
        self.transaction_history.append(transaction)
        self.last_activity = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def generate_transaction_id(self):
        """Generate unique transaction ID"""
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
    
    def deposit(self, amount: float, description: str = "Cash deposit"):
        """Deposit money to account"""
        if amount <= 0:
            return False, "Amount must be positive"
        
        if not self.is_active:
            return False, "Account is inactive"
        
        self.balance += amount
        self.add_transaction("deposit", amount, description)
        return True, f"Successfully deposited ${amount:.2f}. New balance: ${self.balance:.2f}"
    
    def withdraw(self, amount: float, description: str = "Cash withdrawal"):
        """Withdraw money from account"""
        if amount <= 0:
            return False, "Amount must be positive"
        
        if not self.is_active:
            return False, "Account is inactive"
        
        if amount > self.balance:
            return False, f"Insufficient funds. Available balance: ${self.balance:.2f}"
        
        self.balance -= amount
        self.add_transaction("withdrawal", amount, description)
        return True, f"Successfully withdrew ${amount:.2f}. New balance: ${self.balance:.2f}"
    
    def check_balance(self):
        """Get current balance"""
        return self.balance
    
    def verify_pin(self, entered_pin: str):
        """Verify PIN for security"""
        return self.pin == entered_pin
    
    def change_pin(self, old_pin: str, new_pin: str):
        """Change account PIN"""
        if not self.verify_pin(old_pin):
            return False, "Incorrect current PIN"
        
        if len(new_pin) != 4 or not new_pin.isdigit():
            return False, "PIN must be 4 digits"
        
        self.pin = new_pin
        return True, "PIN changed successfully"
    
    def deactivate_account(self):
        """Deactivate account"""
        self.is_active = False
        self.add_transaction("account_action", 0, "Account deactivated")
    
    def get_recent_transactions(self, count: int = 10):
        """Get recent transactions"""
        return self.transaction_history[-count:] if self.transaction_history else []
    
    def to_dict(self):
        return {
            'account_number': self.account_number,
            'account_holder': self.account_holder,
            'account_type': self.account_type,
            'balance': self.balance,
            'pin': self.pin,
            'is_active': self.is_active,
            'creation_date': self.creation_date,
            'last_activity': self.last_activity,
            'transaction_history': [t.to_dict() for t in self.transaction_history]
        }
    
    @classmethod
    def from_dict(cls, data):
        account = cls(
            data['account_number'],
            data['account_holder'],
            data['account_type'],
            0.0,  # We'll set balance separately
            data['pin']
        )
        account.balance = data['balance']
        account.is_active = data['is_active']
        account.creation_date = data['creation_date']
        account.last_activity = data['last_activity']
        account.transaction_history = [Transaction.from_dict(t) for t in data['transaction_history']]
        return account

class BankSystem:
    """Main banking system"""
    def __init__(self):
        self.accounts = {}  # account_number -> BankAccount
        self.data_file = "bank_data.json"
        self.current_session_account = None
        self.load_data()
    
    def generate_account_number(self):
        """Generate unique account number"""
        while True:
            # Generate 10-digit account number
            account_number = ''.join(random.choices(string.digits, k=10))
            if account_number not in self.accounts:
                return account_number
    
    def validate_account_number(self, account_number: str):
        """Validate user-entered account number"""
        # Remove any spaces or hyphens
        account_number = account_number.replace(" ", "").replace("-", "")
        
        # Check if it's all digits
        if not account_number.isdigit():
            return False, "Account number must contain only digits"
        
        # Check length (allow 6-12 digits for flexibility)
        if len(account_number) < 6 or len(account_number) > 12:
            return False, "Account number must be between 6-12 digits"
        
        # Check if already exists
        if account_number in self.accounts:
            return False, "Account number already exists. Please choose a different one"
        
        return True, account_number
    
    def create_account(self, account_holder: str, account_number: str = None, account_type: str = "Savings", 
                      initial_deposit: float = 0.0, pin: str = None):
        """Create new bank account"""
        if not account_holder.strip():
            return False, "Account holder name cannot be empty"
        
        if initial_deposit < 0:
            return False, "Initial deposit cannot be negative"
        
        # Handle account number
        if account_number and account_number.strip():
            # User provided account number - validate it
            valid, result = self.validate_account_number(account_number.strip())
            if not valid:
                return False, result
            account_number = result
        else:
            # Generate random account number
            account_number = self.generate_account_number()
        
        # Generate PIN if not provided
        if pin is None:
            pin = ''.join(random.choices(string.digits, k=4))
        elif len(pin) != 4 or not pin.isdigit():
            return False, "PIN must be 4 digits"
        
        account = BankAccount(account_number, account_holder, account_type, initial_deposit, pin)
        self.accounts[account_number] = account
        
        return True, f"Account created successfully!\nAccount Number: {account_number}\nPIN: {pin}"
    
    def login(self, account_number: str, pin: str):
        """Login to account"""
        if account_number not in self.accounts:
            return False, "Account not found"
        
        account = self.accounts[account_number]
        if not account.verify_pin(pin):
            return False, "Incorrect PIN"
        
        if not account.is_active:
            return False, "Account is inactive"
        
        self.current_session_account = account_number
        return True, f"Welcome, {account.account_holder}!"
    
    def logout(self):
        """Logout from current session"""
        self.current_session_account = None
        return "Logged out successfully"
    
    def get_current_account(self):
        """Get currently logged in account"""
        if self.current_session_account:
            return self.accounts[self.current_session_account]
        return None
    
    def transfer_money(self, from_account: str, to_account: str, amount: float, pin: str):
        """Transfer money between accounts"""
        if from_account not in self.accounts:
            return False, "Source account not found"
        
        if to_account not in self.accounts:
            return False, "Destination account not found"
        
        if from_account == to_account:
            return False, "Cannot transfer to the same account"
        
        source_account = self.accounts[from_account]
        dest_account = self.accounts[to_account]
        
        if not source_account.verify_pin(pin):
            return False, "Incorrect PIN"
        
        if not source_account.is_active or not dest_account.is_active:
            return False, "One or both accounts are inactive"
        
        if amount <= 0:
            return False, "Transfer amount must be positive"
        
        if amount > source_account.balance:
            return False, f"Insufficient funds. Available: ${source_account.balance:.2f}"
        
        # Perform transfer
        source_account.balance -= amount
        dest_account.balance += amount
        
        # Record transactions
        source_account.add_transaction("transfer_out", amount, f"Transfer to {to_account}")
        dest_account.add_transaction("transfer_in", amount, f"Transfer from {from_account}")
        
        return True, f"Successfully transferred ${amount:.2f} from {from_account} to {to_account}"
    
    def get_account_summary(self, account_number: str):
        """Get account summary"""
        if account_number not in self.accounts:
            return None
        
        account = self.accounts[account_number]
        return {
            'account_number': account.account_number,
            'account_holder': account.account_holder,
            'account_type': account.account_type,
            'balance': account.balance,
            'is_active': account.is_active,
            'creation_date': account.creation_date,
            'last_activity': account.last_activity,
            'total_transactions': len(account.transaction_history)
        }
    
    def search_accounts(self, query: str):
        """Search accounts by holder name"""
        results = []
        query = query.lower()
        for account in self.accounts.values():
            if query in account.account_holder.lower():
                results.append(account)
        return results
    
    def save_data(self):
        """Save all data to JSON file"""
        data = {
            'accounts': {k: v.to_dict() for k, v in self.accounts.items()},
            'last_update': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        try:
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
            return True, "Data saved successfully!"
        except Exception as e:
            return False, f"Error saving data: {e}"
    
    def load_data(self):
        """Load data from JSON file"""
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
            
            self.accounts = {k: BankAccount.from_dict(v) for k, v in data.get('accounts', {}).items()}
            return True, "Data loaded successfully!"
        except FileNotFoundError:
            return True, "No existing data found. Starting fresh!"
        except Exception as e:
            return False, f"Error loading data: {e}"

def display_menu():
    """Display main menu"""
    print("\n" + "="*60)
    print("              BANK ACCOUNT SIMULATION SYSTEM")
    print("="*60)
    print("1. Create New Account")
    print("2. Login to Account")
    print("3. Logout")
    print("4. Deposit Money")
    print("5. Withdraw Money")
    print("6. Check Balance")
    print("7. Transfer Money")
    print("8. View Transaction History")
    print("9. Change PIN")
    print("10. Account Summary")
    print("11. Search Accounts")
    print("12. Save Data")
    print("13. Exit")
    print("-" * 60)

def display_transaction_history(account):
    """Display account transaction history"""
    if not account.transaction_history:
        print("No transactions found.")
        return
    
    print(f"\nTransaction History for Account: {account.account_number}")
    print("=" * 90)
    print(f"{'Date/Time':<20} {'Type':<12} {'Amount':<12} {'Balance':<12} {'Description':<20}")
    print("-" * 90)
    
    for transaction in account.transaction_history[-20:]:  # Show last 20 transactions
        print(f"{transaction.timestamp:<20} {transaction.transaction_type.title():<12} "
              f"${transaction.amount:<11.2f} ${transaction.balance_after:<11.2f} {transaction.description[:19]:<20}")

def main():
    bank = BankSystem()
    
    while True:
        display_menu()
        
        try:
            choice = int(input("Enter your choice (1-13): "))
            
            if choice == 1:  # Create Account
                print("\n--- Create New Account ---")
                name = input("Enter account holder name: ").strip()
                
                # Account number option
                print("\nAccount Number Options:")
                print("1. Choose your own account number")
                print("2. Generate random account number")
                
                try:
                    acc_num_choice = int(input("Choose option (1-2): "))
                    if acc_num_choice == 1:
                        account_number = input("Enter your preferred account number (6-12 digits): ").strip()
                    else:
                        account_number = None
                except ValueError:
                    account_number = None
                
                print("\nAccount Types:")
                print("1. Savings")
                print("2. Checking") 
                print("3. Business")
                
                try:
                    acc_type_choice = int(input("Choose account type (1-3): "))
                    account_types = ["Savings", "Checking", "Business"]
                    account_type = account_types[acc_type_choice - 1] if 1 <= acc_type_choice <= 3 else "Savings"
                except (ValueError, IndexError):
                    account_type = "Savings"
                
                try:
                    initial_deposit = float(input("Enter initial deposit amount (0 or more): $") or 0)
                except ValueError:
                    initial_deposit = 0
                
                custom_pin = input("Enter 4-digit PIN (or press Enter for random): ").strip()
                pin = custom_pin if len(custom_pin) == 4 and custom_pin.isdigit() else None
                
                success, message = bank.create_account(name, account_number, account_type, initial_deposit, pin)
                print(f"\n{message}")
            
            elif choice == 2:  # Login
                print("\n--- Login ---")
                account_number = input("Enter account number: ").strip()
                pin = input("Enter PIN: ").strip()
                
                success, message = bank.login(account_number, pin)
                print(f"\n{message}")
            
            elif choice == 3:  # Logout
                message = bank.logout()
                print(f"\n{message}")
            
            elif choice == 4:  # Deposit
                account = bank.get_current_account()
                if not account:
                    print("\nPlease login first!")
                    continue
                
                print(f"\n--- Deposit Money (Account: {account.account_number}) ---")
                try:
                    amount = float(input("Enter deposit amount: $"))
                    description = input("Enter description (optional): ").strip() or "Cash deposit"
                    
                    success, message = account.deposit(amount, description)
                    print(f"\n{message}")
                except ValueError:
                    print("Invalid amount entered!")
            
            elif choice == 5:  # Withdraw
                account = bank.get_current_account()
                if not account:
                    print("\nPlease login first!")
                    continue
                
                print(f"\n--- Withdraw Money (Account: {account.account_number}) ---")
                try:
                    amount = float(input("Enter withdrawal amount: $"))
                    description = input("Enter description (optional): ").strip() or "Cash withdrawal"
                    
                    success, message = account.withdraw(amount, description)
                    print(f"\n{message}")
                except ValueError:
                    print("Invalid amount entered!")
            
            elif choice == 6:  # Check Balance
                account = bank.get_current_account()
                if not account:
                    print("\nPlease login first!")
                    continue
                
                balance = account.check_balance()
                print(f"\nCurrent Balance: ${balance:.2f}")
                print(f"Account Type: {account.account_type}")
                print(f"Last Activity: {account.last_activity}")
            
            elif choice == 7:  # Transfer Money
                print("\n--- Transfer Money ---")
                from_account = input("Enter source account number: ").strip()
                to_account = input("Enter destination account number: ").strip()
                try:
                    amount = float(input("Enter transfer amount: $"))
                except ValueError:
                    print("Invalid amount!")
                    continue
                    
                pin = input("Enter source account PIN: ").strip()
                
                success, message = bank.transfer_money(from_account, to_account, amount, pin)
                print(f"\n{message}")
            
            elif choice == 8:  # Transaction History
                account = bank.get_current_account()
                if not account:
                    print("\nPlease login first!")
                    continue
                
                display_transaction_history(account)
            
            elif choice == 9:  # Change PIN
                account = bank.get_current_account()
                if not account:
                    print("\nPlease login first!")
                    continue
                
                print("\n--- Change PIN ---")
                old_pin = input("Enter current PIN: ").strip()
                new_pin = input("Enter new PIN (4 digits): ").strip()
                
                success, message = account.change_pin(old_pin, new_pin)
                print(f"\n{message}")
            
            elif choice == 10:  # Account Summary
                account = bank.get_current_account()
                if not account:
                    print("\nPlease login first!")
                    continue
                
                summary = bank.get_account_summary(account.account_number)
                print(f"\n--- Account Summary ---")
                print(f"Account Number: {summary['account_number']}")
                print(f"Account Holder: {summary['account_holder']}")
                print(f"Account Type: {summary['account_type']}")
                print(f"Current Balance: ${summary['balance']:.2f}")
                print(f"Account Status: {'Active' if summary['is_active'] else 'Inactive'}")
                print(f"Created On: {summary['creation_date']}")
                print(f"Last Activity: {summary['last_activity']}")
                print(f"Total Transactions: {summary['total_transactions']}")
            
            elif choice == 11:  # Search Accounts
                print("\n--- Search Accounts ---")
                query = input("Enter account holder name to search: ").strip()
                
                results = bank.search_accounts(query)
                if results:
                    print(f"\nFound {len(results)} account(s):")
                    print("-" * 80)
                    print(f"{'Account Number':<15} {'Holder Name':<25} {'Type':<12} {'Balance':<12}")
                    print("-" * 80)
                    for account in results:
                        print(f"{account.account_number:<15} {account.account_holder[:24]:<25} "
                              f"{account.account_type:<12} ${account.balance:<11.2f}")
                else:
                    print("No accounts found matching your search.")
            
            elif choice == 12:  # Save Data
                success, message = bank.save_data()
                print(f"\n{message}")
            
            elif choice == 13:  # Exit
                success, message = bank.save_data()
                print(f"\n{message}")
                print("Thank you for using Bank Account Simulation System!")
                break
            
            else:
                print("Invalid choice! Please enter a number between 1-13.")
        
        except ValueError:
            print("Invalid input! Please enter a number.")
        except KeyboardInterrupt:
            print("\n\nProgram interrupted. Saving data...")
            bank.save_data()
            break

if __name__ == "__main__":
    main()