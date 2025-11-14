"""
main.py
This is the main entry point for the Banking Management System.
It initializes and runs the application.
"""

from gui import run_gui
import sys

def main():
    """
    Main function that starts the banking application.
    """
    print("=" * 50)
    print("ADIT BANK - Banking Management System")
    print("=" * 50)
    print("Starting ATM Interface...")
    print("=" * 50)
    
    try:
        # Run the GUI application
        run_gui()
        
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user.")
        sys.exit(0)
        
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        print("Please check your database connection and try again.")
        sys.exit(1)

# Entry point
if __name__ == "__main__":
    main()
