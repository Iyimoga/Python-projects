import time
from datetime import datetime

class ATMSimulator:
    """
    A simple ATM simulator that handles user authentication and basic banking operations.
    """
    
    def __init__(self):
        """
        Initialize the ATM with predefined user accounts.
        Each account has a PIN and balance stored in dictionaries.
        """
        # Dictionary storing account numbers as keys and PINs as values
        self.accounts = {
            "1234567890": "1234",
            "9876543210": "5678",
            "1111222233": "0000",
            "5555666677": "9999"
        }
        
        # Dictionary storing account balances
        self.balances = {
            "1234567890": 1500.00,
            "9876543210": 2500.50,
            "1111222233": 750.25,
            "5555666677": 3200.75
        }
        
        # Track current logged-in user
        self.current_user = None
        self.max_attempts = 3  # Maximum PIN attempts allowed
    
    def display_welcome(self):
        """
        Display welcome message and ATM interface header.
        """
        print("\n" + "="*50)
        print("       WELCOME TO SIMPLE ATM SIMULATOR")
        print("="*50)
        print("Current Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print("-"*50)
    
    def authenticate_user(self):
        """
        Handle user authentication by verifying account number and PIN.
        Returns True if authentication successful, False otherwise.
        """
        print("\n--- USER AUTHENTICATION ---")
        
        # Get account number from user
        account_number = input("Enter your account number (10 digits): ").strip()
        
        # Validate account number format
        if len(account_number) != 10 or not account_number.isdigit():
            print("❌ Invalid account number format. Must be 10 digits.")
            return False
        
        # Check if account exists
        if account_number not in self.accounts:
            print("❌ Account not found. Please check your account number.")
            return False
        
        # PIN verification with limited attempts
        attempts = 0
        while attempts < self.max_attempts:
            pin = input("Enter your 4-digit PIN: ").strip()
            
            # Validate PIN format
            if len(pin) != 4 or not pin.isdigit():
                print("❌ Invalid PIN format. Must be 4 digits.")
                attempts += 1
                print(f"Attempts remaining: {self.max_attempts - attempts}")
                continue
            
            # Check if PIN matches
            if self.accounts[account_number] == pin:
                self.current_user = account_number
                print("✅ Authentication successful!")
                print(f"Welcome, Account Holder #{account_number}")
                return True
            else:
                attempts += 1
                remaining = self.max_attempts - attempts
                if remaining > 0:
                    print(f"❌ Incorrect PIN. {remaining} attempts remaining.")
                else:
                    print("❌ Too many incorrect attempts. Access denied.")
                    print("🔒 Account temporarily locked for security.")
        
        return False
    
    def display_menu(self):
        """
        Display the main ATM operations menu.
        """
        print("\n" + "-"*40)
        print("         ATM MAIN MENU")
        print("-"*40)
        print("1. 💰 Check Balance")
        print("2. 💸 Withdraw Money")
        print("3. 💳 Deposit Money")
        print("4. 📋 Mini Statement")
        print("5. 🔧 Change PIN")
        print("6. 🚪 Exit")
        print("-"*40)
    
    def check_balance(self):
        """
        Display current account balance.
        """
        print("\n--- BALANCE INQUIRY ---")
        balance = self.balances[self.current_user]
        print(f"Account Number: {self.current_user}")
        print(f"Current Balance: ${balance:,.2f}")
        print(f"Available Balance: ${balance:,.2f}")
        
        # Simulate processing time
        print("Processing...")
        time.sleep(1)
        print("✅ Balance inquiry completed.")
    
    def withdraw_money(self):
        """
        Handle money withdrawal with validation and balance checking.
        """
        print("\n--- CASH WITHDRAWAL ---")
        current_balance = self.balances[self.current_user]
        
        print(f"Current Balance: ${current_balance:,.2f}")
        
        try:
            # Get withdrawal amount from user
            amount = float(input("Enter withdrawal amount: $"))
            
            # Validate withdrawal amount
            if amount <= 0:
                print("❌ Invalid amount. Must be greater than $0.")
                return
            
            # Check if amount is multiple of 10 (ATM constraint)
            if amount % 10 != 0:
                print("❌ Amount must be in multiples of $10.")
                return
            
            # Check daily withdrawal limit (example: $1000)
            if amount > 1000:
                print("❌ Daily withdrawal limit is $1000.")
                return
            
            # Check sufficient balance
            if amount > current_balance:
                print("❌ Insufficient funds.")
                print(f"Available Balance: ${current_balance:,.2f}")
                return
            
            # Process withdrawal
            print("Processing withdrawal...")
            time.sleep(2)
            
            # Update balance
            self.balances[self.current_user] -= amount
            new_balance = self.balances[self.current_user]
            
            # Display transaction success
            print("✅ Transaction successful!")
            print(f"Amount Withdrawn: ${amount:,.2f}")
            print(f"Remaining Balance: ${new_balance:,.2f}")
            print("💵 Please take your cash.")
            
        except ValueError:
            print("❌ Invalid input. Please enter a valid number.")
    
    def deposit_money(self):
        """
        Handle money deposit with validation.
        """
        print("\n--- CASH DEPOSIT ---")
        current_balance = self.balances[self.current_user]
        
        print(f"Current Balance: ${current_balance:,.2f}")
        
        try:
            # Get deposit amount from user
            amount = float(input("Enter deposit amount: $"))
            
            # Validate deposit amount
            if amount <= 0:
                print("❌ Invalid amount. Must be greater than $0.")
                return
            
            # Check maximum deposit limit (example: $5000 per transaction)
            if amount > 5000:
                print("❌ Maximum deposit limit per transaction is $5000.")
                return
            
            # Process deposit
            print("Processing deposit...")
            time.sleep(2)
            
            # Update balance
            self.balances[self.current_user] += amount
            new_balance = self.balances[self.current_user]
            
            # Display transaction success
            print("✅ Deposit successful!")
            print(f"Amount Deposited: ${amount:,.2f}")
            print(f"New Balance: ${new_balance:,.2f}")
            
        except ValueError:
            print("❌ Invalid input. Please enter a valid number.")
    
    def mini_statement(self):
        """
        Display a mini statement (simplified version showing current status).
        In a real ATM, this would show recent transaction history.
        """
        print("\n--- MINI STATEMENT ---")
        print(f"Account Number: {self.current_user}")
        print(f"Statement Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("-" * 30)
        
        # In a real system, this would fetch recent transactions from database
        # For simulation, we'll show current balance and account status
        balance = self.balances[self.current_user]
        print(f"Current Balance: ${balance:,.2f}")
        print(f"Account Status: Active")
        print(f"Last Login: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        print("-" * 30)
        print("✅ Statement generated successfully.")
        print("📧 Full statement can be sent via email upon request.")
    
    def change_pin(self):
        """
        Allow user to change their PIN with proper verification.
        """
        print("\n--- CHANGE PIN ---")
        
        # Verify current PIN first
        current_pin = input("Enter your current PIN: ").strip()
        
        if self.accounts[self.current_user] != current_pin:
            print("❌ Current PIN is incorrect.")
            return
        
        # Get new PIN
        while True:
            new_pin = input("Enter new 4-digit PIN: ").strip()
            
            # Validate new PIN format
            if len(new_pin) != 4 or not new_pin.isdigit():
                print("❌ PIN must be exactly 4 digits.")
                continue
            
            # Confirm new PIN
            confirm_pin = input("Confirm new PIN: ").strip()
            
            if new_pin != confirm_pin:
                print("❌ PINs do not match. Please try again.")
                continue
            
            # Check if new PIN is different from current
            if new_pin == current_pin:
                print("❌ New PIN must be different from current PIN.")
                continue
            
            # Update PIN
            self.accounts[self.current_user] = new_pin
            print("✅ PIN changed successfully!")
            print("🔐 Please remember your new PIN.")
            break
    
    def logout(self):
        """
        Handle user logout and cleanup.
        """
        print("\n--- LOGOUT ---")
        print(f"Thank you for using our ATM service, Account #{self.current_user}")
        print("🔒 Logging out for your security...")
        time.sleep(1)
        
        # Clear current user session
        self.current_user = None
        print("✅ Logged out successfully.")
        print("👋 Have a great day!")
    
    def run(self):
        """
        Main method to run the ATM simulator.
        Controls the overall flow of the application.
        """
        # Display welcome message
        self.display_welcome()
        
        # Authenticate user
        if not self.authenticate_user():
            print("\n🚫 Authentication failed. Exiting ATM session.")
            return
        
        # Main ATM operations loop
        while True:
            try:
                # Display menu and get user choice
                self.display_menu()
                choice = input("Select an option (1-6): ").strip()
                
                # Process user choice
                if choice == "1":
                    self.check_balance()
                elif choice == "2":
                    self.withdraw_money()
                elif choice == "3":
                    self.deposit_money()
                elif choice == "4":
                    self.mini_statement()
                elif choice == "5":
                    self.change_pin()
                elif choice == "6":
                    self.logout()
                    break
                else:
                    print("❌ Invalid option. Please select 1-6.")
                
                # Ask if user wants to perform another transaction
                if choice in ["1", "2", "3", "4", "5"]:
                    continue_session = input("\nWould you like to perform another transaction? (y/n): ").strip().lower()
                    if continue_session not in ['y', 'yes']:
                        self.logout()
                        break
                        
            except KeyboardInterrupt:
                print("\n\n🚫 Session interrupted by user.")
                self.logout()
                break
            except Exception as e:
                print(f"\n❌ An unexpected error occurred: {e}")
                print("Please try again or contact support.")


# Main execution block
if __name__ == "__main__":
    """
    Entry point of the program.
    Creates an ATM instance and starts the simulation.
    """
    print("🏧 Initializing ATM System...")
    time.sleep(1)
    
    # Create ATM instance and run
    atm = ATMSimulator()
    
    # Display sample account information for testing
    print("\n📋 Sample Accounts for Testing:")
    print("Account: 1234567890, PIN: 1234, Balance: $1,500.00")
    print("Account: 9876543210, PIN: 5678, Balance: $2,500.50")
    print("Account: 1111222233, PIN: 0000, Balance: $750.25")
    print("Account: 5555666677, PIN: 9999, Balance: $3,200.75")
    
    # Start ATM simulation
    atm.run()
    
    print("\n🏧 ATM System shutting down...")
    print("Thank you for using Simple ATM Simulator!")