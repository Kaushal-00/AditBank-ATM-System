"""
gui.py
This file contains the Tkinter GUI for the ATM interface.
COMPLETELY REDESIGNED with:
- Multi-step account creation flow
- Phone number duplicate checking
- Improved error handling
- Modern, attractive design
- Better user experience
- FIXED: Separate compact window for account creation
"""

import tkinter as tk
from tkinter import messagebox, scrolledtext, ttk
from account import Account
from customer import Customer
from transaction import Transaction


class BankingGUI:
    """
    BankingGUI class creates the main ATM interface using Tkinter.
    ENHANCED: Modern design with multi-step forms and better error handling.
    FIXED: Separate window for account creation with optimal dimensions.
    """
    
    def __init__(self, root):
        """
        Initialize the GUI application.
        
        Args:
            root: Tkinter root window
        """
        self.root = root
        self.root.title("ADIT Bank - ATM System")
        self.root.geometry("650x750")
        self.root.resizable(False, False)
        
        # IMPROVED COLOR SCHEME - Professional banking theme
        self.bg_color = "#0A1929"  # Deep navy blue (darker)
        self.secondary_bg = "#1A2942"  # Card background
        self.fg_color = "#FFFFFF"  # White text
        self.accent_color = "#00E5FF"  # Bright cyan
        self.btn_primary = "#0288D1"  # Professional blue
        self.btn_success = "#00C853"  # Vibrant green
        self.btn_danger = "#D32F2F"  # Professional red
        self.btn_warning = "#FFA000"  # Amber
        self.btn_secondary = "#546E7A"  # Blue gray
        
        # Set background color
        self.root.configure(bg=self.bg_color)
        
        # Store logged-in account
        self.current_account = None
        
        # Variables for multi-step account creation
        self.temp_customer_data = {}  # Stores customer info during registration
        
        # Show login screen initially
        self.show_login_screen()
    
    def clear_screen(self):
        """
        Removes all widgets from the window.
        This is called before showing a new screen.
        """
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def create_header(self, text, font_size=24):
        """
        UTILITY FUNCTION: Creates a consistent header for all screens.
        
        Args:
            text (str): Header text to display
            font_size (int): Size of the font
        """
        header = tk.Label(
            self.root,
            text=text,
            font=("Segoe UI", font_size, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        )
        header.pack(pady=15)
        return header
    
    def create_button(self, parent, text, command, bg_color, width=20, height=2):
        """
        UTILITY FUNCTION: Creates a consistent styled button with hover effect.
        
        Args:
            parent: Parent widget
            text (str): Button text
            command: Function to call when clicked
            bg_color (str): Background color
            width (int): Button width
            height (int): Button height
            
        Returns:
            Button widget
        """
        button = tk.Button(
            parent,
            text=text,
            font=("Segoe UI", 11, "bold"),
            bg=bg_color,
            fg="white",
            width=width,
            height=height,
            command=command,
            relief=tk.FLAT,
            cursor="hand2",
            activebackground=self._darken_color(bg_color),
            activeforeground="white",
            borderwidth=0
        )
        return button
    
    def _darken_color(self, hex_color):
        """
        UTILITY FUNCTION: Darkens a hex color for hover effect.
        
        Args:
            hex_color (str): Hex color code
            
        Returns:
            str: Darkened hex color
        """
        hex_color = hex_color.lstrip('#')
        r, g, b = int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16)
        r, g, b = max(0, r - 30), max(0, g - 30), max(0, b - 30)
        return f'#{r:02x}{g:02x}{b:02x}'
    
    def center_window(self, window, width, height):
        """
        UTILITY FUNCTION: Centers a window on the screen.
        
        Args:
            window: The Tkinter window to center
            width (int): Window width
            height (int): Window height
        """
        # Get screen dimensions
        screen_width = window.winfo_screenwidth()
        screen_height = window.winfo_screenheight()
        
        # Calculate position
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        
        # Set geometry
        window.geometry(f"{width}x{height}+{x}+{y}")
    
    def show_login_screen(self):
        """
        Displays the login screen.
        """
        self.clear_screen()
        
        # Main container frame
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Bank name header with icon
        bank_header = tk.Frame(main_frame, bg=self.bg_color)
        bank_header.pack(pady=(25, 10))
        
        bank_name = tk.Label(
            bank_header,
            text="🏦 ADIT BANK",
            font=("Segoe UI", 32, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        )
        bank_name.pack()
        
        # Subtitle
        subtitle = tk.Label(
            main_frame,
            text="Secure ATM Banking System",
            font=("Segoe UI", 12),
            bg=self.bg_color,
            fg="#B0BEC5"
        )
        subtitle.pack(pady=(0, 20))
        
        # Login card frame
        login_card = tk.Frame(
            main_frame, 
            bg=self.secondary_bg, 
            relief=tk.FLAT,
            highlightbackground=self.accent_color,
            highlightthickness=1
        )
        login_card.pack(pady=10, padx=50, fill=tk.BOTH)
        
        # Login title
        login_title = tk.Label(
            login_card,
            text="🔐 Login to Your Account",
            font=("Segoe UI", 15, "bold"),
            bg=self.secondary_bg,
            fg=self.fg_color
        )
        login_title.pack(pady=(20, 15))
        
        # Account number section
        account_label = tk.Label(
            login_card,
            text="Account Number:",
            font=("Segoe UI", 10, "bold"),
            bg=self.secondary_bg,
            fg="#90CAF9",
            anchor="w"
        )
        account_label.pack(pady=(10, 3), padx=30, fill=tk.X)
        
        account_entry_frame = tk.Frame(login_card, bg=self.secondary_bg)
        account_entry_frame.pack(pady=(0, 10), padx=30, fill=tk.X)
        
        self.account_entry = tk.Entry(
            account_entry_frame,
            font=("Segoe UI", 11),
            relief=tk.SOLID,
            bd=1,
            highlightthickness=2,
            highlightbackground="#37474F",
            highlightcolor=self.accent_color
        )
        self.account_entry.pack(fill=tk.X, ipady=8)
        
        # PIN section
        pin_label = tk.Label(
            login_card,
            text="PIN:",
            font=("Segoe UI", 10, "bold"),
            bg=self.secondary_bg,
            fg="#90CAF9",
            anchor="w"
        )
        pin_label.pack(pady=(10, 3), padx=30, fill=tk.X)
        
        pin_entry_frame = tk.Frame(login_card, bg=self.secondary_bg)
        pin_entry_frame.pack(pady=(0, 10), padx=30, fill=tk.X)
        
        self.pin_entry = tk.Entry(
            pin_entry_frame,
            font=("Segoe UI", 11),
            show="●",
            relief=tk.SOLID,
            bd=1,
            highlightthickness=2,
            highlightbackground="#37474F",
            highlightcolor=self.accent_color
        )
        self.pin_entry.pack(fill=tk.X, ipady=8)
        
        # Login button
        login_btn = self.create_button(
            login_card,
            "LOGIN",
            self.login,
            self.btn_primary,
            width=30,
            height=2
        )
        login_btn.pack(pady=(20, 25), padx=30)
        
        # Separator
        separator_frame = tk.Frame(main_frame, bg=self.bg_color)
        separator_frame.pack(pady=15)
        
        separator = tk.Label(
            separator_frame,
            text="────────  OR  ────────",
            font=("Segoe UI", 10),
            bg=self.bg_color,
            fg="#546E7A"
        )
        separator.pack()
        
        # Create account button
        create_btn = self.create_button(
            main_frame,
            "✨ Create New Account",
            self.show_create_account_step1,
            self.btn_success,
            width=30,
            height=2
        )
        create_btn.pack(pady=(10, 20))
        
        # Footer
        footer = tk.Label(
            main_frame,
            text="© 2025 ADIT Bank. All rights reserved.",
            font=("Segoe UI", 8),
            bg=self.bg_color,
            fg="#546E7A"
        )
        footer.pack(side=tk.BOTTOM, pady=10)
    
    def login(self):
        """
        Handles login authentication.
        """
        account_number = self.account_entry.get().strip()
        pin = self.pin_entry.get().strip()
        
        if not account_number or not pin:
            messagebox.showerror("❌ Error", "Please enter both account number and PIN!")
            return
        
        account = Account.authenticate(account_number, pin)
        
        if account:
            self.current_account = account
            customer = Customer.get_customer_by_id(account.customer_id)
            welcome_name = customer.name if customer else "User"
            messagebox.showinfo("✅ Success", f"Welcome back, {welcome_name}!")
            self.show_main_menu()
        else:
            messagebox.showerror("❌ Error", "Invalid account number or PIN!\nPlease try again.")
    
    def show_create_account_step1(self):
        """
        NEW FUNCTION: Opens a separate window for Step 1 of account creation.
        FIXED: Compact blue card window with optimal dimensions.
        """
        # Create new top-level window
        self.create_window = tk.Toplevel(self.root)
        self.create_window.title("ADIT Bank - Create Account")
        self.create_window.configure(bg=self.bg_color)
        self.create_window.resizable(False, False)
        
        # Set optimal window size and center it
        window_width = 500
        window_height = 650
        self.center_window(self.create_window, window_width, window_height)
        
        # Make it modal (stay on top)
        self.create_window.transient(self.root)
        self.create_window.grab_set()
        
        # Header
        header = tk.Label(
            self.create_window,
            text="Create New Account",
            font=("Segoe UI", 20, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        )
        header.pack(pady=(20, 8))
        
        # Progress indicator
        progress = tk.Label(
            self.create_window,
            text="● ━━━━━ ○   Step 1 of 2",
            font=("Segoe UI", 10),
            bg=self.bg_color,
            fg="#90CAF9"
        )
        progress.pack(pady=5)
        
        # Blue card frame - perfectly sized
        card = tk.Frame(
            self.create_window,
            bg=self.secondary_bg,
            relief=tk.FLAT,
            highlightbackground=self.accent_color,
            highlightthickness=2
        )
        card.pack(pady=15, padx=30, fill=tk.BOTH, expand=True)
        
        # Card title
        card_title = tk.Label(
            card,
            text="📝 Personal Details",
            font=("Segoe UI", 14, "bold"),
            bg=self.secondary_bg,
            fg=self.fg_color
        )
        card_title.pack(pady=(20, 15))
        
        # Full Name
        tk.Label(
            card,
            text="Full Name:",
            font=("Segoe UI", 10, "bold"),
            bg=self.secondary_bg,
            fg="#90CAF9",
            anchor="w"
        ).pack(pady=(10, 3), padx=35, fill=tk.X)
        
        self.name_entry = tk.Entry(
            card,
            font=("Segoe UI", 11),
            relief=tk.SOLID,
            bd=1,
            highlightthickness=2,
            highlightbackground="#37474F",
            highlightcolor=self.accent_color
        )
        self.name_entry.pack(pady=(0, 10), padx=35, fill=tk.X, ipady=7)
        
        # Phone Number
        tk.Label(
            card,
            text="Phone Number (10 digits):",
            font=("Segoe UI", 10, "bold"),
            bg=self.secondary_bg,
            fg="#90CAF9",
            anchor="w"
        ).pack(pady=(10, 3), padx=35, fill=tk.X)
        
        self.phone_entry = tk.Entry(
            card,
            font=("Segoe UI", 11),
            relief=tk.SOLID,
            bd=1,
            highlightthickness=2,
            highlightbackground="#37474F",
            highlightcolor=self.accent_color
        )
        self.phone_entry.pack(pady=(0, 10), padx=35, fill=tk.X, ipady=7)
        
        # Email Address
        tk.Label(
            card,
            text="Email Address:",
            font=("Segoe UI", 10, "bold"),
            bg=self.secondary_bg,
            fg="#90CAF9",
            anchor="w"
        ).pack(pady=(10, 3), padx=35, fill=tk.X)
        
        self.email_entry = tk.Entry(
            card,
            font=("Segoe UI", 11),
            relief=tk.SOLID,
            bd=1,
            highlightthickness=2,
            highlightbackground="#37474F",
            highlightcolor=self.accent_color
        )
        self.email_entry.pack(pady=(0, 10), padx=35, fill=tk.X, ipady=7)
        
        # Account Type
        tk.Label(
            card,
            text="Account Type:",
            font=("Segoe UI", 10, "bold"),
            bg=self.secondary_bg,
            fg="#90CAF9",
            anchor="w"
        ).pack(pady=(10, 3), padx=35, fill=tk.X)
        
        self.account_type_var = tk.StringVar(value="SAVINGS")
        account_type_dropdown = ttk.Combobox(
            card,
            textvariable=self.account_type_var,
            values=["SAVINGS", "CURRENT", "SALARY"],
            font=("Segoe UI", 11),
            state="readonly"
        )
        account_type_dropdown.pack(pady=(0, 10), padx=35, fill=tk.X, ipady=5)
        
        # Next button
        next_btn = self.create_button(
            card,
            "Next ➡️",
            self.validate_and_go_to_step2,
            self.btn_primary,
            width=28,
            height=2
        )
        next_btn.pack(pady=(20, 15))
        
        # Cancel button
        cancel_btn = self.create_button(
            self.create_window,
            "✖ Cancel",
            self.create_window.destroy,
            self.btn_secondary,
            width=25,
            height=1
        )
        cancel_btn.pack(pady=(5, 15))
    
    def validate_and_go_to_step2(self):
        """
        Validates Step 1 data before moving to Step 2.
        """
        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()
        account_type = self.account_type_var.get()
        
        if not all([name, phone, email]):
            messagebox.showerror("❌ Error", "All fields are required!\nPlease fill in all information.")
            return
        
        if not Customer.validate_phone(phone):
            messagebox.showerror(
                "❌ Invalid Phone Number",
                "Phone number must be exactly 10 digits!\nExample: 9998881723"
            )
            return
        
        if Customer.check_phone_exists(phone):
            messagebox.showerror(
                "⚠️ Account Already Exists",
                "An account already exists for this phone number!\n\n"
                "Each phone number can only have one account.\n"
                "If you forgot your account details, please contact customer support."
            )
            return
        
        if not Customer.validate_email(email):
            messagebox.showerror(
                "❌ Invalid Email",
                "Please enter a valid email address!\nExample: name@example.com"
            )
            return
        
        if Customer.check_email_exists(email):
            messagebox.showerror(
                "⚠️ Email Already Registered",
                "An account with this email already exists!\n\n"
                "Please use a different email address."
            )
            return
        
        self.temp_customer_data = {
            'name': name,
            'phone': phone,
            'email': email,
            'account_type': account_type
        }
        
        # Close step 1 window
        self.create_window.destroy()
        
        # Open step 2 window
        self.show_create_account_step2()
    
    def show_create_account_step2(self):
        """
        NEW FUNCTION: Opens a separate window for Step 2 of account creation.
        FIXED: Compact blue card window for PIN setup.
        """
        # Create new top-level window
        self.create_window = tk.Toplevel(self.root)
        self.create_window.title("ADIT Bank - Create Account")
        self.create_window.configure(bg=self.bg_color)
        self.create_window.resizable(False, False)
        
        # Set optimal window size and center it
        window_width = 500
        window_height = 580
        self.center_window(self.create_window, window_width, window_height)
        
        # Make it modal
        self.create_window.transient(self.root)
        self.create_window.grab_set()
        
        # Header
        header = tk.Label(
            self.create_window,
            text="Create New Account",
            font=("Segoe UI", 20, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        )
        header.pack(pady=(20, 8))
        
        # Progress indicator
        progress = tk.Label(
            self.create_window,
            text="○ ━━━━━ ●   Step 2 of 2",
            font=("Segoe UI", 10),
            bg=self.bg_color,
            fg="#90CAF9"
        )
        progress.pack(pady=5)
        
        # Blue card frame
        card = tk.Frame(
            self.create_window,
            bg=self.secondary_bg,
            relief=tk.FLAT,
            highlightbackground=self.accent_color,
            highlightthickness=2
        )
        card.pack(pady=15, padx=30, fill=tk.BOTH, expand=True)
        
        # Card title
        card_title = tk.Label(
            card,
            text="🔐 Set Your PIN",
            font=("Segoe UI", 14, "bold"),
            bg=self.secondary_bg,
            fg=self.fg_color
        )
        card_title.pack(pady=(20, 8))
        
        # Info
        info = tk.Label(
            card,
            text="Your PIN will be used to access your account.\nPlease remember it!",
            font=("Segoe UI", 9),
            bg=self.secondary_bg,
            fg="#90A4AE",
            justify=tk.CENTER
        )
        info.pack(pady=(0, 15))
        
        # Set PIN
        tk.Label(
            card,
            text="Set 4-Digit PIN:",
            font=("Segoe UI", 10, "bold"),
            bg=self.secondary_bg,
            fg="#90CAF9",
            anchor="w"
        ).pack(pady=(10, 3), padx=35, fill=tk.X)
        
        self.new_pin_entry = tk.Entry(
            card,
            font=("Segoe UI", 12),
            show="●",
            relief=tk.SOLID,
            bd=1,
            justify=tk.CENTER,
            highlightthickness=2,
            highlightbackground="#37474F",
            highlightcolor=self.accent_color
        )
        self.new_pin_entry.pack(pady=(0, 10), padx=35, fill=tk.X, ipady=8)
        
        # Confirm PIN
        tk.Label(
            card,
            text="Confirm PIN:",
            font=("Segoe UI", 10, "bold"),
            bg=self.secondary_bg,
            fg="#90CAF9",
            anchor="w"
        ).pack(pady=(10, 3), padx=35, fill=tk.X)
        
        self.confirm_pin_entry = tk.Entry(
            card,
            font=("Segoe UI", 12),
            show="●",
            relief=tk.SOLID,
            bd=1,
            justify=tk.CENTER,
            highlightthickness=2,
            highlightbackground="#37474F",
            highlightcolor=self.accent_color
        )
        self.confirm_pin_entry.pack(pady=(0, 10), padx=35, fill=tk.X, ipady=8)
        
        # Initial Deposit
        tk.Label(
            card,
            text="Initial Deposit Amount (₹):",
            font=("Segoe UI", 10, "bold"),
            bg=self.secondary_bg,
            fg="#90CAF9",
            anchor="w"
        ).pack(pady=(10, 3), padx=35, fill=tk.X)
        
        self.initial_deposit_entry = tk.Entry(
            card,
            font=("Segoe UI", 11),
            relief=tk.SOLID,
            bd=1,
            justify=tk.CENTER,
            highlightthickness=2,
            highlightbackground="#37474F",
            highlightcolor=self.accent_color
        )
        self.initial_deposit_entry.pack(pady=(0, 10), padx=35, fill=tk.X, ipady=7)
        
        # Create Account button
        create_btn = self.create_button(
            card,
            "✅ Create Account",
            self.process_create_account,
            self.btn_success,
            width=28,
            height=2
        )
        create_btn.pack(pady=(20, 15))
        
        # Back button
        back_btn = self.create_button(
            self.create_window,
            "⬅️ Back",
            lambda: [self.create_window.destroy(), self.show_create_account_step1()],
            self.btn_secondary,
            width=25,
            height=1
        )
        back_btn.pack(pady=(5, 15))
    
    def process_create_account(self):
        """
        Processes the complete account creation after Step 2.
        """
        try:
            pin = self.new_pin_entry.get().strip()
            confirm_pin = self.confirm_pin_entry.get().strip()
            initial_deposit_str = self.initial_deposit_entry.get().strip()
            
            if not all([pin, confirm_pin, initial_deposit_str]):
                messagebox.showerror("❌ Error", "All fields are required!")
                return
            
            if not Account.validate_pin(pin):
                messagebox.showerror(
                    "❌ Invalid PIN",
                    "PIN must be exactly 4 digits!\nExample: 1234"
                )
                return
            
            if pin != confirm_pin:
                messagebox.showerror(
                    "❌ PINs Don't Match",
                    "The PINs you entered do not match!\nPlease try again."
                )
                return
            
            try:
                initial_deposit = float(initial_deposit_str)
                if initial_deposit < 0:
                    messagebox.showerror(
                        "❌ Invalid Amount",
                        "Initial deposit cannot be negative!"
                    )
                    return
            except ValueError:
                messagebox.showerror(
                    "❌ Invalid Amount",
                    "Please enter a valid number for initial deposit!"
                )
                return
            
            customer = Customer(
                name=self.temp_customer_data['name'],
                phone=self.temp_customer_data['phone'],
                email=self.temp_customer_data['email']
            )
            
            customer_id, error_message = customer.save_to_database()
            
            if not customer_id:
                messagebox.showerror("❌ Error", error_message)
                return
            
            account = Account(
                account_number=None,
                customer_id=customer_id,
                pin=pin,
                balance=initial_deposit,
                account_type=self.temp_customer_data['account_type']
            )
            
            success, account_number, error = account.create_account()
            
            if success and account_number:
                messagebox.showinfo(
                    "🎉 Account Created Successfully!",
                    f"Your account has been created successfully!\n\n"
                    f"📋 Account Details:\n"
                    f"━━━━━━━━━━━━━━━━━━━━━━\n"
                    f"Account Number: {account_number}\n"
                    f"Account Type: {self.temp_customer_data['account_type']}\n"
                    f"Initial Balance: ₹{initial_deposit:.2f}\n"
                    f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
                    f"🔐 Your PIN: {pin}\n\n"
                    f"⚠️ IMPORTANT:\n"
                    f"Please remember your Account Number and PIN!\n"
                    f"You will need them to login."
                )
                
                self.temp_customer_data = {}
                self.create_window.destroy()
            else:
                messagebox.showerror(
                    "❌ Account Creation Failed",
                    f"Failed to create account!\n\n{error if error else 'Unknown error occurred.'}"
                )
                
        except Exception as e:
            messagebox.showerror(
                "❌ Error",
                f"An unexpected error occurred:\n{str(e)}"
            )
    
    def show_main_menu(self):
        """
        Displays the main ATM menu after successful login.
        """
        self.clear_screen()
        
        # Header
        bank_name = tk.Label(
            self.root,
            text="🏦 ADIT BANK",
            font=("Segoe UI", 26, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        )
        bank_name.pack(pady=(20, 10))
        
        # Account info card
        info_card = tk.Frame(
            self.root, 
            bg=self.secondary_bg,
            relief=tk.FLAT,
            highlightbackground=self.accent_color,
            highlightthickness=1
        )
        info_card.pack(pady=10, padx=50, fill=tk.X)
        
        info = tk.Label(
            info_card,
            text=f"👤 Account: {self.current_account.account_number}",
            font=("Segoe UI", 11, "bold"),
            bg=self.secondary_bg,
            fg=self.fg_color
        )
        info.pack(pady=12)
        
        # Menu frame
        menu_frame = tk.Frame(self.root, bg=self.bg_color)
        menu_frame.pack(pady=15)
        
        btn_width = 28
        btn_height = 2
        pady_val = 6
        
        # Balance Check button
        balance_btn = self.create_button(
            menu_frame,
            "💰 Check Balance",
            self.check_balance,
            self.btn_primary,
            btn_width,
            btn_height
        )
        balance_btn.pack(pady=pady_val)
        
        # Deposit button
        deposit_btn = self.create_button(
            menu_frame,
            "💵 Deposit Money",
            self.show_deposit_screen,
            self.btn_success,
            btn_width,
            btn_height
        )
        deposit_btn.pack(pady=pady_val)
        
        # Withdraw button
        withdraw_btn = self.create_button(
            menu_frame,
            "💸 Withdraw Money",
            self.show_withdraw_screen,
            self.btn_danger,
            btn_width,
            btn_height
        )
        withdraw_btn.pack(pady=pady_val)
        
        # Transaction History button
        history_btn = self.create_button(
            menu_frame,
            "📊 Transaction History",
            self.show_transaction_history,
            self.btn_primary,
            btn_width,
            btn_height
        )
        history_btn.pack(pady=pady_val)
        
        # Change PIN button
        pin_btn = self.create_button(
            menu_frame,
            "🔐 Change PIN",
            self.show_change_pin_screen,
            self.btn_warning,
            btn_width,
            btn_height
        )
        pin_btn.pack(pady=pady_val)
        
        # Logout button
        logout_btn = self.create_button(
            menu_frame,
            "🚪 Logout",
            self.logout,
            self.btn_danger,
            btn_width,
            btn_height
        )
        logout_btn.pack(pady=pady_val)
    
    def check_balance(self):
        """
        Displays current account balance.
        """
        balance = self.current_account.check_balance()
        messagebox.showinfo(
            "💰 Account Balance",
            f"Your current balance is:\n\n"
            f"₹ {balance:,.2f}\n\n"
            f"Account: {self.current_account.account_number}"
        )
    
    def show_deposit_screen(self):
        """
        Displays the deposit screen.
        """
        self.clear_screen()
        
        self.create_header("💵 Deposit Money", 22)
        
        input_card = tk.Frame(
            self.root, 
            bg=self.secondary_bg,
            relief=tk.FLAT,
            highlightbackground=self.accent_color,
            highlightthickness=1
        )
        input_card.pack(pady=40, padx=60, fill=tk.BOTH)
        
        info = tk.Label(
            input_card,
            text=f"Account: {self.current_account.account_number}",
            font=("Segoe UI", 10),
            bg=self.secondary_bg,
            fg="#90A4AE"
        )
        info.pack(pady=(15, 20))
        
        tk.Label(
            input_card,
            text="Enter Deposit Amount (₹):",
            font=("Segoe UI", 12, "bold"),
            bg=self.secondary_bg,
            fg=self.fg_color
        ).pack(pady=(10, 5))
        
        self.amount_entry = tk.Entry(
            input_card,
            font=("Segoe UI", 14),
            relief=tk.SOLID,
            bd=1,
            justify=tk.CENTER,
            highlightthickness=2,
            highlightbackground="#37474F",
            highlightcolor=self.accent_color
        )
        self.amount_entry.pack(pady=10, padx=40, fill=tk.X, ipady=10)
        
        deposit_btn = self.create_button(
            input_card,
            "✅ DEPOSIT",
            self.process_deposit,
            self.btn_success,
            width=25,
            height=2
        )
        deposit_btn.pack(pady=(25, 20))
        
        back_btn = self.create_button(
            self.root,
            "⬅️ Back to Menu",
            self.show_main_menu,
            self.btn_secondary,
            width=22,
            height=1
        )
        back_btn.pack(pady=15)
    
    def process_deposit(self):
        """
        Processes the deposit transaction.
        """
        try:
            amount = float(self.amount_entry.get())
            self.current_account.deposit(amount)
            messagebox.showinfo(
                "✅ Deposit Successful",
                f"₹{amount:,.2f} deposited successfully!\n\n"
                f"New Balance: ₹{self.current_account.balance:,.2f}"
            )
            self.show_main_menu()
        except ValueError as e:
            messagebox.showerror("❌ Error", str(e))
        except Exception as e:
            messagebox.showerror("❌ Error", "Invalid amount! Please enter a valid number.")
    
    def show_withdraw_screen(self):
        """
        Displays the withdrawal screen.
        """
        self.clear_screen()
        
        self.create_header("💸 Withdraw Money", 22)
        
        input_card = tk.Frame(
            self.root, 
            bg=self.secondary_bg,
            relief=tk.FLAT,
            highlightbackground=self.accent_color,
            highlightthickness=1
        )
        input_card.pack(pady=40, padx=60, fill=tk.BOTH)
        
        info = tk.Label(
            input_card,
            text=f"Account: {self.current_account.account_number}\n"
                 f"Available Balance: ₹{self.current_account.check_balance():,.2f}",
            font=("Segoe UI", 10),
            bg=self.secondary_bg,
            fg="#90A4AE",
            justify=tk.CENTER
        )
        info.pack(pady=(15, 20))
        
        tk.Label(
            input_card,
            text="Enter Withdrawal Amount (₹):",
            font=("Segoe UI", 12, "bold"),
            bg=self.secondary_bg,
            fg=self.fg_color
        ).pack(pady=(10, 5))
        
        self.amount_entry = tk.Entry(
            input_card,
            font=("Segoe UI", 14),
            relief=tk.SOLID,
            bd=1,
            justify=tk.CENTER,
            highlightthickness=2,
            highlightbackground="#37474F",
            highlightcolor=self.accent_color
        )
        self.amount_entry.pack(pady=10, padx=40, fill=tk.X, ipady=10)
        
        withdraw_btn = self.create_button(
            input_card,
            "✅ WITHDRAW",
            self.process_withdrawal,
            self.btn_danger,
            width=25,
            height=2
        )
        withdraw_btn.pack(pady=(25, 20))
        
        back_btn = self.create_button(
            self.root,
            "⬅️ Back to Menu",
            self.show_main_menu,
            self.btn_secondary,
            width=22,
            height=1
        )
        back_btn.pack(pady=15)
    
    def process_withdrawal(self):
        """
        Processes the withdrawal transaction.
        """
        try:
            amount = float(self.amount_entry.get())
            self.current_account.withdraw(amount)
            messagebox.showinfo(
                "✅ Withdrawal Successful",
                f"₹{amount:,.2f} withdrawn successfully!\n\n"
                f"New Balance: ₹{self.current_account.balance:,.2f}"
            )
            self.show_main_menu()
        except ValueError as e:
            messagebox.showerror("❌ Error", str(e))
        except Exception as e:
            messagebox.showerror("❌ Error", "Invalid amount! Please enter a valid number.")
    
    def show_transaction_history(self):
        """
        Displays recent transaction history.
        """
        self.clear_screen()
        
        self.create_header("📊 Transaction History", 20)
        
        info = tk.Label(
            self.root,
            text=f"Account: {self.current_account.account_number}",
            font=("Segoe UI", 10),
            bg=self.bg_color,
            fg="#90A4AE"
        )
        info.pack(pady=5)
        
        transactions = self.current_account.get_transaction_history(15)
        
        text_frame = tk.Frame(
            self.root, 
            bg=self.secondary_bg,
            relief=tk.FLAT,
            highlightbackground=self.accent_color,
            highlightthickness=1
        )
        text_frame.pack(pady=15, padx=35, fill=tk.BOTH, expand=True)
        
        text_widget = scrolledtext.ScrolledText(
            text_frame,
            font=("Courier New", 9),
            width=60,
            height=18,
            wrap=tk.WORD,
            bg="#0D1B2A",
            fg="#FFFFFF",
            relief=tk.FLAT,
            borderwidth=0
        )
        text_widget.pack(pady=8, padx=8, fill=tk.BOTH, expand=True)
        
        if transactions:
            for trans in transactions:
                text_widget.insert(tk.END, f"{'='*55}\n")
                text_widget.insert(tk.END, f"Date: {trans['transaction_date']}\n")
                text_widget.insert(tk.END, f"Type: {trans['transaction_type']}\n")
                text_widget.insert(tk.END, f"Amount: ₹{trans['amount']:,.2f}\n")
                text_widget.insert(tk.END, f"Balance After: ₹{trans['balance_after']:,.2f}\n")
                text_widget.insert(tk.END, f"{'='*55}\n\n")
        else:
            text_widget.insert(tk.END, "No transactions found.")
        
        text_widget.config(state=tk.DISABLED)
        
        back_btn = self.create_button(
            self.root,
            "⬅️ Back to Menu",
            self.show_main_menu,
            self.btn_secondary,
            width=22,
            height=1
        )
        back_btn.pack(pady=15)
    
    def show_change_pin_screen(self):
        """
        Displays the change PIN screen.
        """
        self.clear_screen()
        
        self.create_header("🔐 Change PIN", 22)
        
        input_card = tk.Frame(
            self.root, 
            bg=self.secondary_bg,
            relief=tk.FLAT,
            highlightbackground=self.accent_color,
            highlightthickness=1
        )
        input_card.pack(pady=30, padx=60, fill=tk.BOTH)
        
        title = tk.Label(
            input_card,
            text="Update Your Security PIN",
            font=("Segoe UI", 13, "bold"),
            bg=self.secondary_bg,
            fg=self.fg_color
        )
        title.pack(pady=(15, 20))
        
        tk.Label(
            input_card,
            text="Current PIN:",
            font=("Segoe UI", 10, "bold"),
            bg=self.secondary_bg,
            fg="#90CAF9",
            anchor="w"
        ).pack(pady=(10, 3), padx=40, fill=tk.X)
        
        self.old_pin_entry = tk.Entry(
            input_card,
            font=("Segoe UI", 12),
            show="●",
            relief=tk.SOLID,
            bd=1,
            justify=tk.CENTER,
            highlightthickness=2,
            highlightbackground="#37474F",
            highlightcolor=self.accent_color
        )
        self.old_pin_entry.pack(pady=(0, 8), padx=40, fill=tk.X, ipady=8)
        
        tk.Label(
            input_card,
            text="New PIN:",
            font=("Segoe UI", 10, "bold"),
            bg=self.secondary_bg,
            fg="#90CAF9",
            anchor="w"
        ).pack(pady=(8, 3), padx=40, fill=tk.X)
        
        self.new_pin_entry = tk.Entry(
            input_card,
            font=("Segoe UI", 12),
            show="●",
            relief=tk.SOLID,
            bd=1,
            justify=tk.CENTER,
            highlightthickness=2,
            highlightbackground="#37474F",
            highlightcolor=self.accent_color
        )
        self.new_pin_entry.pack(pady=(0, 8), padx=40, fill=tk.X, ipady=8)
        
        tk.Label(
            input_card,
            text="Confirm New PIN:",
            font=("Segoe UI", 10, "bold"),
            bg=self.secondary_bg,
            fg="#90CAF9",
            anchor="w"
        ).pack(pady=(8, 3), padx=40, fill=tk.X)
        
        self.confirm_pin_entry = tk.Entry(
            input_card,
            font=("Segoe UI", 12),
            show="●",
            relief=tk.SOLID,
            bd=1,
            justify=tk.CENTER,
            highlightthickness=2,
            highlightbackground="#37474F",
            highlightcolor=self.accent_color
        )
        self.confirm_pin_entry.pack(pady=(0, 8), padx=40, fill=tk.X, ipady=8)
        
        change_btn = self.create_button(
            input_card,
            "✅ CHANGE PIN",
            self.process_pin_change,
            self.btn_warning,
            width=25,
            height=2
        )
        change_btn.pack(pady=(20, 20))
        
        back_btn = self.create_button(
            self.root,
            "⬅️ Back to Menu",
            self.show_main_menu,
            self.btn_secondary,
            width=22,
            height=1
        )
        back_btn.pack(pady=15)
    
    def process_pin_change(self):
        """
        Processes the PIN change request.
        """
        try:
            old_pin = self.old_pin_entry.get()
            new_pin = self.new_pin_entry.get()
            confirm_pin = self.confirm_pin_entry.get()
            
            if not old_pin or not new_pin or not confirm_pin:
                messagebox.showerror("❌ Error", "All fields are required!")
                return
            
            if new_pin != confirm_pin:
                messagebox.showerror(
                    "❌ PINs Don't Match",
                    "New PIN and Confirm PIN do not match!\nPlease try again."
                )
                return
            
            self.current_account.change_pin(old_pin, new_pin)
            messagebox.showinfo(
                "✅ PIN Changed Successfully",
                "Your PIN has been updated successfully!\n\n"
                "Please use your new PIN for future logins."
            )
            self.show_main_menu()
            
        except ValueError as e:
            messagebox.showerror("❌ Error", str(e))
    
    def logout(self):
        """
        Logs out the current user.
        """
        confirm = messagebox.askyesno(
            "🚪 Logout",
            "Are you sure you want to logout?"
        )
        
        if confirm:
            self.current_account = None
            messagebox.showinfo("✅ Logged Out", "You have been logged out successfully!")
            self.show_login_screen()


def run_gui():
    """
    Main function to run the GUI application.
    """
    root = tk.Tk()
    app = BankingGUI(root)
    root.mainloop()
