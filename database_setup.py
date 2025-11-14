"""
database_setup.py
This file handles the MySQL database connection for the banking system.
It creates a connection pool that can be reused throughout the application.
"""

import mysql.connector
from mysql.connector import Error

# Database configuration - these are the credentials to connect to MySQL
DB_CONFIG = {
    'host': 'localhost',      # MySQL server location (localhost means on this computer)
    'user': 'root',           # MySQL username
    'password': 'Kkaushal@07', # MySQL password
    'database': 'bank_management_system'  # The database we created
}

def get_database_connection():
    """
    Creates and returns a connection to the MySQL database.
    
    Returns:
        connection: MySQL connection object if successful
        None: If connection fails
    """
    try:
        # Attempt to connect to the database using the credentials
        connection = mysql.connector.connect(**DB_CONFIG)
        
        if connection.is_connected():
            # Connection successful
            return connection
            
    except Error as e:
        # If there's an error, print it
        print(f"Error connecting to MySQL database: {e}")
        return None

def close_database_connection(connection):
    """
    Safely closes the database connection.
    
    Args:
        connection: The MySQL connection object to close
    """
    try:
        if connection and connection.is_connected():
            connection.close()
            # Connection closed successfully
    except Error as e:
        print(f"Error closing database connection: {e}")

def execute_query(query, params=None, fetch=False):
    """
    Executes a SQL query on the database.
    This is a helper function that handles connection, execution, and closing.
    
    Args:
        query (str): The SQL query to execute
        params (tuple): Parameters to pass to the query (optional)
        fetch (bool): Whether to fetch results (SELECT queries)
        
    Returns:
        result: Query results if fetch=True, otherwise None
    """
    connection = get_database_connection()
    if not connection:
        return None
    
    cursor = None
    try:
        # Create a cursor to execute queries
        cursor = connection.cursor(dictionary=True)  # dictionary=True returns results as dict
        
        # Execute the query with parameters if provided
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        
        # If this is a SELECT query, fetch the results
        if fetch:
            result = cursor.fetchall()
            return result
        else:
            # For INSERT, UPDATE, DELETE queries, commit the changes
            connection.commit()
            return cursor.lastrowid  # Return the ID of inserted row
            
    except Error as e:
        print(f"Database error: {e}")
        return None
        
    finally:
        # Always close cursor and connection
        if cursor:
            cursor.close()
        close_database_connection(connection)
