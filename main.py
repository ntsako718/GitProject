#!/usr/bin/env python3
"""
Simple Task Manager - Main Application
"""

from task_manager import TaskManager
from utils import get_user_input, clear_screen


def show_menu():
    """Display the main menu options"""
    print("\n" + "="*40)
    print("       SIMPLE TASK MANAGER")
    print("="*40)
    print("1. Add a new task")
    print("2. List all tasks")
    print("3. Mark task as complete")
    print("4. Exit")
    print("="*40)


def main():
    """Main application loop"""
    task_manager = TaskManager()
    
    print("Welcome to Simple Task Manager!")
    print("Perfect for Git workflow training!")
    
    while True:
        show_menu()
        choice = get_user_input("Enter your choice (1-4): ")
        
        if choice == "1":
            clear_screen()
            task_description = get_user_input("Enter task description: ")
            if task_description.strip():
                task_manager.add_task(task_description)
                print(f"✅ Task added: {task_description}")
            else:
                print("❌ Task description cannot be empty!")
                
        elif choice == "2":
            clear_screen()
            task_manager.list_tasks()
            
        elif choice == "3":
            clear_screen()
            task_manager.list_tasks()
            try:
                task_id = int(get_user_input("Enter task ID to complete: "))
                # BUG: This will be fixed by Team Member 3
                task_manager.complete_task(task_id - 1)  # Off by one error!
                print("✅ Task marked as complete!")
            except (ValueError, IndexError):
                print("❌ Invalid task ID!")
                
        elif choice == "4":
            print("👋 Thanks for using Simple Task Manager!")
            print("Great job practicing Git workflows!")
            break
            
        else:
            print("❌ Invalid choice! Please select 1-4.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()