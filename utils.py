"""
Utility functions for the Task Manager
"""

import os
import sys


def get_user_input(prompt):
    """Get user input with error handling"""
    try:
        return input(prompt).strip()
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
        sys.exit(0)
    except EOFError:
        return ""


def clear_screen():
    """Clear the terminal screen"""
    # NOTE: Team Member 3 will add input validation functions here
    os.system('cls' if os.name == 'nt' else 'clear')


def validate_input(user_input, input_type="string"):
    """Validate user input - TO BE IMPLEMENTED by Team Member 3"""
    # This is a placeholder that Team Member 3 will implement
    return True