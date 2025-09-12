"""
Task Manager Core Functionality
"""

import json
import os
from datetime import datetime
from config import TASKS_FILE


class Task:
    """Represents a single task"""
    
    def __init__(self, description, completed=False, created_date=None):
        self.description = description
        self.completed = completed
        self.created_date = created_date or datetime.now().strftime("%Y-%m-%d %H:%M")
    
    def to_dict(self):
        """Convert task to dictionary for JSON storage"""
        return {
            'description': self.description,
            'completed': self.completed,
            'created_date': self.created_date
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create task from dictionary"""
        return cls(
            data['description'],
            data['completed'],
            data['created_date']
        )


class TaskManager:
    """Manages all task operations"""
    
    def __init__(self):
        self.tasks = []
        self.load_tasks()
    
    def add_task(self, description):
        """Add a new task"""
        # NOTE: This method will be modified by Team Members 1 and 2
        task = Task(description)
        self.tasks.append(task)
        self.save_tasks()
    
    def list_tasks(self):
        """Display all tasks"""
        if not self.tasks:
            print("📝 No tasks found! Add some tasks to get started.")
            return
        
        print("\n📋 YOUR TASKS:")
        print("-" * 50)
        for i, task in enumerate(self.tasks, 1):
            status = "✅" if task.completed else "⏳"
            print(f"{i:2d}. {status} {task.description}")
            print(f"     Created: {task.created_date}")
        print("-" * 50)
    
    def complete_task(self, task_index):
        """Mark a task as completed"""
        if 0 <= task_index < len(self.tasks):
            self.tasks[task_index].completed = True
            self.save_tasks()
        else:
            raise IndexError("Task not found")
    
    def save_tasks(self):
        """Save tasks to file"""
        try:
            with open(TASKS_FILE, 'w') as f:
                task_data = [task.to_dict() for task in self.tasks]
                json.dump(task_data, f, indent=2)
        except Exception as e:
            print(f"❌ Error saving tasks: {e}")
    
    def load_tasks(self):
        """Load tasks from file"""
        if os.path.exists(TASKS_FILE):
            try:
                with open(TASKS_FILE, 'r') as f:
                    task_data = json.load(f)
                    self.tasks = [Task.from_dict(data) for data in task_data]
            except Exception as e:
                print(f"❌ Error loading tasks: {e}")
                self.tasks = []