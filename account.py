"""
account.py
This file contains the Account class which handles all banking operations
like deposits, withdrawals, balance checks, and PIN management.
ENHANCED: Improved error handling and return values for better GUI feedback.
"""

from database_setup import execute_query
from transaction import Transaction
import re

class Account:
    """
    Account class represents a bank account.
    It handles all banking operations and maintains account balance.
    """
    
    def __init__(self, account_number, customer_id, pin, balance=0.0, account_type='SAVINGS'):
        """
        Initialize an Account object.
        ENHANCED: Added account_type parameter.
        
        Args:
            account_number (str): Unique account number
            customer_id (int): ID of the customer who owns this account
            pin (str): 4-digit PIN for account security
            balance (float): Current account balance
            account_type (str): Type of account (SAVINGS, CURRENT, etc.)
        """
        self.account_number = account_number
        self.customer_id = customer_id
        self.pin = pin
        self.balance = balance
        self.account_type = account_type
    
    @staticmethod
    def validate_account_number(account_number):
        """
        Validates account number format using regex.
        Valid format: Must start with 12302080601 followed by 3 digits
        
        Args:
            account_number (str): Account number to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        # Pattern: starts with 12302080601 followed by exactly 3 digits
        account_pattern = r'^12302080601\d{3}$'
        
        if re.match(account_pattern, account_number):
            return True
        return False
    
    @staticmethod
    def validate_pin(pin):
        """
        Validates PIN format.
        Valid format: Exactly 4 digits
        
        Args:
            pin (str): PIN to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        # PIN must be exactly 4 digits
        pin_pattern = r'^\d{4}$'
        
        if re.match(pin_pattern, pin):
            return True
        return False
    
    @staticmethod
    def generate_account_number():
        """
        Generates a new account number using the MySQL function.
        
        Returns:
            str: New account number
        """
        query = "SELECT get_next_account_number() AS account_number"
        result = execute_query(query, fetch=True)
        
        if result and len(result) > 0:
            return result[0]['account_number']
        
        # If function fails, return default starting number
        return '12302080601051'
    
    def create_account(self):
        """
        Creates a new account in the database.
        ENHANCED: Now returns tuple (success, account_number, error_message) for better error handling.
        
        Returns:
            tuple: (success:bool, account_number:str, error_message:str)
        """
        # Validate PIN format
        if not self.validate_pin(self.pin):
            return (False, None, "PIN must be exactly 4 digits!")
        
        # Generate new account number
        self.account_number = self.generate_account_number()
        
        # Insert account into database
        query = """
            INSERT INTO accounts (account_number, customer_id, pin, balance, account_type)
            VALUES (%s, %s, %s, %s, %s)
        """
        params = (self.account_number, self.customer_id, self.pin, self.balance, self.account_type)
        
        try:
            result = execute_query(query, params)
            
            # Check if the account was actually created
            # execute_query returns the lastrowid for INSERT queries
            # For accounts, we should verify by checking if account exists
            verify_query = "SELECT * FROM accounts WHERE account_number = %s"
            verify_result = execute_query(verify_query, (self.account_number,), fetch=True)
            
            if verify_result and len(verify_result) > 0:
                # Account successfully created
                # Log the account creation as a transaction
                Transaction.log_transaction(
                    self.account_number,
                    'ACCOUNT_CREATED',
                    self.balance,
                    self.balance
                )
                return (True, self.account_number, None)
            else:
                return (False, None, "Failed to verify account creation in database.")
                
        except Exception as e:
            return (False, None, f"Database error: {str(e)}")
    
    def deposit(self, amount):
        """
        Deposits money into the account.
        
        Args:
            amount (float): Amount to deposit
            
        Returns:
            bool: True if successful, False otherwise
            
        Raises:
            ValueError: If amount is invalid
        """
        # Validate amount
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero!")
        
        # Update balance
        self.balance += amount
        
        # Update database
        query = "UPDATE accounts SET balance = %s WHERE account_number = %s"
        execute_query(query, (self.balance, self.account_number))
        
        # Log transaction to database
        trans_query = """
            INSERT INTO transactions (account_number, transaction_type, amount, balance_after)
            VALUES (%s, %s, %s, %s)
        """
        execute_query(trans_query, (self.account_number, 'DEPOSIT', amount, self.balance))
        
        # Log to file
        Transaction.log_transaction(self.account_number, 'DEPOSIT', amount, self.balance)
        
        return True
    
    def withdraw(self, amount):
        """
        Withdraws money from the account.
        
        Args:
            amount (float): Amount to withdraw
            
        Returns:
            bool: True if successful, False otherwise
            
        Raises:
            ValueError: If amount is invalid or insufficient balance
        """
        # Validate amount
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero!")
        
        # Check sufficient balance
        if amount > self.balance:
            raise ValueError(f"Insufficient balance! Current balance: ₹{self.balance:.2f}")
        
        # Update balance
        self.balance -= amount
        
        # Update database
        query = "UPDATE accounts SET balance = %s WHERE account_number = %s"
        execute_query(query, (self.balance, self.account_number))
        
        # Log transaction to database
        trans_query = """
            INSERT INTO transactions (account_number, transaction_type, amount, balance_after)
            VALUES (%s, %s, %s, %s)
        """
        execute_query(trans_query, (self.account_number, 'WITHDRAWAL', amount, self.balance))
        
        # Log to file
        Transaction.log_transaction(self.account_number, 'WITHDRAWAL', amount, self.balance)
        
        return True
    
    def check_balance(self):
        """
        Returns the current account balance.
        
        Returns:
            float: Current balance
        """
        # Refresh balance from database to ensure accuracy
        query = "SELECT balance FROM accounts WHERE account_number = %s"
        result = execute_query(query, (self.account_number,), fetch=True)
        
        if result and len(result) > 0:
            self.balance = float(result[0]['balance'])
        
        return self.balance
    
    def change_pin(self, old_pin, new_pin):
        """
        Changes the account PIN.
        
        Args:
            old_pin (str): Current PIN for verification
            new_pin (str): New PIN to set
            
        Returns:
            bool: True if successful, False otherwise
            
        Raises:
            ValueError: If PINs are invalid
        """
        # Verify old PIN
        if old_pin != self.pin:
            raise ValueError("Incorrect current PIN!")
        
        # Validate new PIN
        if not self.validate_pin(new_pin):
            raise ValueError("New PIN must be exactly 4 digits!")
        
        # Don't allow same PIN
        if old_pin == new_pin:
            raise ValueError("New PIN must be different from current PIN!")
        
        # Update PIN in database
        query = "UPDATE accounts SET pin = %s WHERE account_number = %s"
        execute_query(query, (new_pin, self.account_number))
        
        # Update object
        self.pin = new_pin
        
        # Log the PIN change
        Transaction.log_transaction(self.account_number, 'PIN_CHANGED', 0, self.balance)
        
        return True
    
    @staticmethod
    def authenticate(account_number, pin):
        """
        Authenticates an account with account number and PIN.
        
        Args:
            account_number (str): Account number
            pin (str): PIN to verify
            
        Returns:
            Account: Account object if authentication successful, None otherwise
        """
        # Query database for account
        query = """
            SELECT * FROM accounts 
            WHERE account_number = %s AND pin = %s
        """
        result = execute_query(query, (account_number, pin), fetch=True)
        
        if result and len(result) > 0:
            account_data = result[0]
            return Account(
                account_number=account_data['account_number'],
                customer_id=account_data['customer_id'],
                pin=account_data['pin'],
                balance=float(account_data['balance']),
                account_type=account_data.get('account_type', 'SAVINGS')
            )
        
        return None
    
    @staticmethod
    def get_account_by_number(account_number):
        """
        Retrieves account by account number (without PIN verification).
        
        Args:
            account_number (str): Account number
            
        Returns:
            Account: Account object if found, None otherwise
        """
        query = "SELECT * FROM accounts WHERE account_number = %s"
        result = execute_query(query, (account_number,), fetch=True)
        
        if result and len(result) > 0:
            account_data = result[0]
            return Account(
                account_number=account_data['account_number'],
                customer_id=account_data['customer_id'],
                pin=account_data['pin'],
                balance=float(account_data['balance']),
                account_type=account_data.get('account_type', 'SAVINGS')
            )
        
        return None
    
    def get_transaction_history(self, limit=10):
        """
        Retrieves recent transaction history for this account.
        
        Args:
            limit (int): Maximum number of transactions to retrieve
            
        Returns:
            list: List of transaction dictionaries
        """
        query = """
            SELECT * FROM transactions 
            WHERE account_number = %s 
            ORDER BY transaction_date DESC 
            LIMIT %s
        """
        result = execute_query(query, (self.account_number, limit), fetch=True)
        
        return result if result else []
    
    def __str__(self):
        """
        String representation of the Account object.
        
        Returns:
            str: Formatted account information
        """
        return f"Account: {self.account_number} | Balance: ₹{self.balance:.2f}"
