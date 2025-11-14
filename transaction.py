"""
transaction.py
This file handles transaction logging to a local text file.
It creates a permanent record of all transactions outside the database.
"""

from datetime import datetime
import os

class Transaction:
    """
    Transaction class handles logging of all banking transactions to a file.
    This provides an additional backup of all activities.
    """
    
    # File name for storing transaction logs
    TRANSACTION_FILE = "transaction_history.txt"
    
    @staticmethod
    def log_transaction(account_number, transaction_type, amount, balance_after):
        """
        Logs a transaction to the transaction history file.
        
        Args:
            account_number (str): Account number involved
            transaction_type (str): Type of transaction (DEPOSIT, WITHDRAWAL, etc.)
            amount (float): Transaction amount
            balance_after (float): Balance after transaction
        """
        try:
            # Get current timestamp
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # Format the transaction log entry
            log_entry = (
                f"[{timestamp}] "
                f"Account: {account_number} | "
                f"Type: {transaction_type} | "
                f"Amount: ₹{amount:.2f} | "
                f"Balance After: ₹{balance_after:.2f}\n"
            )
            
            # Append to file (create if doesn't exist)
            with open(Transaction.TRANSACTION_FILE, 'a', encoding='utf-8') as file:
                file.write(log_entry)
                
        except Exception as e:
            print(f"Error logging transaction to file: {e}")
    
    @staticmethod
    def get_account_transactions(account_number, limit=None):
        """
        Retrieves transaction history for a specific account from the file.
        
        Args:
            account_number (str): Account number to search for
            limit (int): Maximum number of transactions to return (optional)
            
        Returns:
            list: List of transaction log entries
        """
        transactions = []
        
        try:
            # Check if file exists
            if not os.path.exists(Transaction.TRANSACTION_FILE):
                return transactions
            
            # Read all lines from file
            with open(Transaction.TRANSACTION_FILE, 'r', encoding='utf-8') as file:
                lines = file.readlines()
            
            # Filter transactions for this account
            for line in lines:
                if f"Account: {account_number}" in line:
                    transactions.append(line.strip())
            
            # Reverse to show most recent first
            transactions.reverse()
            
            # Apply limit if specified
            if limit and len(transactions) > limit:
                transactions = transactions[:limit]
            
            return transactions
            
        except Exception as e:
            print(f"Error reading transaction file: {e}")
            return transactions
    
    @staticmethod
    def get_all_transactions(limit=None):
        """
        Retrieves all transactions from the file.
        
        Args:
            limit (int): Maximum number of transactions to return (optional)
            
        Returns:
            list: List of all transaction log entries
        """
        transactions = []
        
        try:
            # Check if file exists
            if not os.path.exists(Transaction.TRANSACTION_FILE):
                return transactions
            
            # Read all lines from file
            with open(Transaction.TRANSACTION_FILE, 'r', encoding='utf-8') as file:
                transactions = file.readlines()
            
            # Reverse to show most recent first
            transactions.reverse()
            
            # Apply limit if specified
            if limit and len(transactions) > limit:
                transactions = transactions[:limit]
            
            # Remove newline characters
            transactions = [t.strip() for t in transactions]
            
            return transactions
            
        except Exception as e:
            print(f"Error reading transaction file: {e}")
            return transactions
