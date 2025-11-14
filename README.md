# **ADIT Bank – Banking Management System**

- A **fully functional Banking Management System** built using **Python**, **MySQL**, and a **modular OOP architecture**, designed to manage customers, accounts, transactions, and secure banking operations.
- This system uses **regex validation**, **error handling**, **database interaction**, and **transaction logging** for a complete banking workflow.

---

## **Overview**

- This project is a modular banking system that supports:
    - Customer Registration
    - Account Creation
    - Secure Authentication
    - Deposits & Withdrawals
    - Balance Inquiry
    - PIN Management
    - Transaction Logging (Database + Local File Backup)

- The system follows a **clean and scalable architecture**, making it suitable for both academic and practical use.

---

## **Features**

### **Customer Management**

- Register new customers
- Validate email & phone using regex
- Prevent duplicate customers by phone/email
- Retrieve customer details by ID, phone, or email

### **Account Management**

- Create savings/current accounts
- Auto-generate account numbers (MySQL function supported)
- Validate PIN (4-digit)
- Secure PIN update
- Fetch account details

### **Banking Operations**

- Deposit money
- Withdraw money (with balance checks)
- View real-time account balance
- Get last *N* transactions

### **Transaction Logging**

- Logs every transaction to MySQL
- Additional safety log stored in `transaction_history.txt`

### **Database Integration**

- MySQL database with full CRUD operations
- Connection handling
- Automatically commits changes
- Reusable query function

### **Error Handling**

- Detailed validation errors
- Clean return values for GUI integration
- Database failures handled safely

### **Modern UI Design**

- Dark-blue professional banking theme
- Cyan accent colors
- Rounded buttons
- Hover effects
- Fully responsive frames
- Compact card-style windows

---

## **Project File Structure**

```
banking-management-system/
│
├── main.py                  → Main entry point of the program (runs GUI or CLI)
│
├── account.py              → Account class (login, deposit, withdraw, PIN validation)
├── customer.py             → Customer class (customer information + validations)
├── transaction.py          → Transaction class (stores deposit/withdraw logs)
├── transaction_history.txt → Auto-generated transaction log
├── database_setup.py       → Handles all database queries (execute_query)
├── gui.py                  → Complete Tkinter GUI (Modern ATM interface)
│
└── README.md               → Project documentation
```

---

## **How It Works (High-Level Flow)**

### **1. Customer Registration**

- User enters name, phone, email
- System validates format
- Checks duplicates in database
- Saves to MySQL

### **2. Account Creation**

- Customer selects account type
- System generates account number
- Validates PIN
- Stores account in MySQL
- Logs account creation

### **3. Authentication**

- User enters account number + PIN
- System verifies using MySQL
- Returns authenticated `Account` object

### **4. Banking Actions**

#### Deposit

- Amount validated
- Balance updated in DB
- Transaction logged

#### Withdraw

- Checks balance
- Updates balance
- Logs the withdrawal

#### Check Balance

- Always fetches fresh balance from MySQL

#### Change PIN

- Validates old PIN
- Validates new PIN
- Updates in DB
- Logs PIN change

---

## **Technologies Used**

| Technology                 | Purpose                                              |
| -------------------------- | ---------------------------------------------------- |
| **Python**                 | Core logic & OOP design                              |
| **MySQL**                  | Database for customers, accounts, transactions       |
| **mysql-connector-python** | Python-MySQL connection                              |
| **Regex (re module)**      | Email, phone, PIN validation                         |
| **OOP Concepts**           | Class structures for customer, account, transactions |

---

## **Database Tables (MySQL)**

### **customers**

```
customer_id (INT, PK, AUTO_INCREMENT)
name (VARCHAR)
phone (VARCHAR)
email (VARCHAR)
```

### **accounts**

```
account_number (VARCHAR, PK)
customer_id (INT, FK)
pin (VARCHAR)
balance (FLOAT)
account_type (VARCHAR)
```

### **transactions**

```
transaction_id (INT, PK, AUTO_INCREMENT)
account_number (VARCHAR, FK)
transaction_type (VARCHAR)
amount (FLOAT)
balance_after (FLOAT)
transaction_date (TIMESTAMP DEFAULT CURRENT_TIMESTAMP)
```

---

## **Transaction Log File Example**

`transaction_history.txt`

```
2025-02-12 14:31:10 | Account: 12302080601052 | DEPOSIT | Amount: 2000 | Balance After: 5000
2025-02-12 14:32:15 | Account: 12302080601052 | WITHDRAWAL | Amount: 500 | Balance After: 4500
```

---

## **How to Run the Project**

#### 1. Install required Python package

```
pip install mysql-connector-python
```

#### 2. Create the MySQL database

```
CREATE DATABASE bank_management_system;
```

#### 3. Create required tables (customers, accounts, transactions).

#### 4. Update your MySQL credentials

In `database_setup.py`:

```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'YOUR_MYSQL_PASSWORD',
    'database': 'bank_management_system'
}
```

#### 5. Run your main Python UI file or CLI program

(Depending on your project structure)
---
