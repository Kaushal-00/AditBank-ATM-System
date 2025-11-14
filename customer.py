"""
customer.py
This file contains the Customer class which handles customer information
and validation of customer data like email and phone numbers.
ENHANCED: Added duplicate phone number checking functionality.
"""

import re  # Regular expressions library for pattern matching
from database_setup import execute_query

class Customer:
    """
    Customer class represents a bank customer.
    It stores customer information and provides methods to validate and manage customer data.
    """
    
    def __init__(self, name, phone, email, customer_id=None):
        """
        Initialize a Customer object.
        
        Args:
            name (str): Customer's full name
            phone (str): Customer's phone number
            email (str): Customer's email address
            customer_id (int): Database ID (None for new customers)
        """
        self.customer_id = customer_id
        self.name = name
        self.phone = phone
        self.email = email
    
    @staticmethod
    def validate_email(email):
        """
        Validates email format using regular expressions.
        A valid email has: text@text.text format
        
        Args:
            email (str): Email to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        # Email pattern: starts with alphanumeric, has @, domain, and extension
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        # Check if email matches the pattern
        if re.match(email_pattern, email):
            return True
        return False
    
    @staticmethod
    def validate_phone(phone):
        """
        Validates phone number format using regular expressions.
        Valid format: 10 digits
        
        Args:
            phone (str): Phone number to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        # Phone pattern: exactly 10 digits
        phone_pattern = r'^\d{10}$'
        
        # Check if phone matches the pattern
        if re.match(phone_pattern, phone):
            return True
        return False
    
    @staticmethod
    def check_phone_exists(phone):
        """
        NEW FUNCTION: Checks if a phone number already exists in the database.
        This prevents duplicate accounts with the same phone number.
        
        Args:
            phone (str): Phone number to check
            
        Returns:
            bool: True if phone exists, False otherwise
        """
        # Query to check if phone number exists in customers table
        query = "SELECT COUNT(*) as count FROM customers WHERE phone = %s"
        result = execute_query(query, (phone,), fetch=True)
        
        # If result exists and count is greater than 0, phone number exists
        if result and len(result) > 0:
            count = result[0]['count']
            return count > 0
        
        return False
    
    @staticmethod
    def check_email_exists(email):
        """
        NEW FUNCTION: Checks if an email already exists in the database.
        This prevents duplicate accounts with the same email.
        
        Args:
            email (str): Email to check
            
        Returns:
            bool: True if email exists, False otherwise
        """
        # Query to check if email exists in customers table
        query = "SELECT COUNT(*) as count FROM customers WHERE email = %s"
        result = execute_query(query, (email,), fetch=True)
        
        # If result exists and count is greater than 0, email exists
        if result and len(result) > 0:
            count = result[0]['count']
            return count > 0
        
        return False
    
    def save_to_database(self):
        """
        Saves the customer information to the database.
        ENHANCED: Now properly validates and checks for duplicates before saving.
        
        Returns:
            tuple: (customer_id, error_message) - customer_id if successful, 
                   None with error message if failed
        """
        # First validate the email format
        if not self.validate_email(self.email):
            return (None, "Invalid email format! Please enter a valid email address.")
            
        # Validate phone format
        if not self.validate_phone(self.phone):
            return (None, "Invalid phone number! Must be exactly 10 digits.")
        
        # Check if phone number already exists
        if self.check_phone_exists(self.phone):
            return (None, "⚠️ Account already exists for this phone number.")
        
        # Check if email already exists
        if self.check_email_exists(self.email):
            return (None, "⚠️ An account with this email already exists.")
        
        # SQL query to insert customer data
        query = """
            INSERT INTO customers (name, phone, email)
            VALUES (%s, %s, %s)
        """
        params = (self.name, self.phone, self.email)
        
        # Execute the query
        customer_id = execute_query(query, params)
        
        # Check if insertion was successful
        if customer_id:
            self.customer_id = customer_id
            return (customer_id, None)  # Success - return customer_id with no error
        
        return (None, "Database error! Failed to create customer record.")
    
    @staticmethod
    def get_customer_by_id(customer_id):
        """
        Retrieves a customer from database by their ID.
        
        Args:
            customer_id (int): The customer's ID
            
        Returns:
            Customer: Customer object if found, None otherwise
        """
        query = "SELECT * FROM customers WHERE customer_id = %s"
        result = execute_query(query, (customer_id,), fetch=True)
        
        if result and len(result) > 0:
            customer_data = result[0]
            return Customer(
                name=customer_data['name'],
                phone=customer_data['phone'],
                email=customer_data['email'],
                customer_id=customer_data['customer_id']
            )
        return None
    
    @staticmethod
    def get_customer_by_email(email):
        """
        Retrieves a customer from database by their email.
        
        Args:
            email (str): The customer's email
            
        Returns:
            Customer: Customer object if found, None otherwise
        """
        query = "SELECT * FROM customers WHERE email = %s"
        result = execute_query(query, (email,), fetch=True)
        
        if result and len(result) > 0:
            customer_data = result[0]
            return Customer(
                name=customer_data['name'],
                phone=customer_data['phone'],
                email=customer_data['email'],
                customer_id=customer_data['customer_id']
            )
        return None
    
    @staticmethod
    def get_customer_by_phone(phone):
        """
        NEW FUNCTION: Retrieves a customer from database by their phone number.
        
        Args:
            phone (str): The customer's phone number
            
        Returns:
            Customer: Customer object if found, None otherwise
        """
        query = "SELECT * FROM customers WHERE phone = %s"
        result = execute_query(query, (phone,), fetch=True)
        
        if result and len(result) > 0:
            customer_data = result[0]
            return Customer(
                name=customer_data['name'],
                phone=customer_data['phone'],
                email=customer_data['email'],
                customer_id=customer_data['customer_id']
            )
        return None
    
    def __str__(self):
        """
        String representation of the Customer object.
        Used when printing a Customer object.
        
        Returns:
            str: Formatted customer information
        """
        return f"Customer: {self.name} | Phone: {self.phone} | Email: {self.email}"
