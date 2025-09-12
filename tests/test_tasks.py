"""
Basic tests for the Task Manager
"""

import os
import sys
import tempfile
import unittest

# Add parent directory to path to import modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from task_manager import Task, TaskManager
from config import TASKS_FILE


class TestTask(unittest.TestCase):
    """Test the Task class"""
    
    def test_task_creation(self):
        """Test creating a new task"""
        task = Task("Test task")
        self.assertEqual(task.description, "Test task")
        self.assertFalse(task.completed)
        self.assertIsNotNone(task.created_date)
    
    def test_task_to_dict(self):
        """Test converting task to dictionary"""
        task = Task("Test task")
        task_dict = task.to_dict()
        self.assertIn('description', task_dict)
        self.assertIn('completed', task_dict)
        self.assertIn('created_date', task_dict)
    
    def test_task_from_dict(self):
        """Test creating task from dictionary"""
        data = {
            'description': 'Test task',
            'completed': False,
            'created_date': '2024-01-01 12:00'
        }
        task = Task.from_dict(data)
        self.assertEqual(task.description, 'Test task')
        self.assertFalse(task.completed)


class TestTaskManager(unittest.TestCase):
    """Test the TaskManager class"""
    
    def setUp(self):
        """Set up test environment"""
        # Use a temporary file for testing
        self.original_tasks_file = TASKS_FILE
        import config
        config.TASKS_FILE = "test_tasks.json"
        self.task_manager = TaskManager()
    
    def tearDown(self):
        """Clean up test environment"""
        import config
        config.TASKS_FILE = self.original_tasks_file
        # Remove test file if it exists
        if os.path.exists("test_tasks.json"):
            os.remove("test_tasks.json")
    
    def test_add_task(self):
        """Test adding a new task"""
        initial_count = len(self.task_manager.tasks)
        self.task_manager.add_task("Test task")
        self.assertEqual(len(self.task_manager.tasks), initial_count + 1)
        self.assertEqual(self.task_manager.tasks[-1].description, "Test task")
    
    def test_complete_task(self):
        """Test completing a task"""
        self.task_manager.add_task("Test task")
        task_index = len(self.task_manager.tasks) - 1
        self.task_manager.complete_task(task_index)
        self.assertTrue(self.task_manager.tasks[task_index].completed)
    
    def test_complete_invalid_task(self):
        """Test completing an invalid task"""
        with self.assertRaises(IndexError):
            self.task_manager.complete_task(999)


def run_tests():
    """Run all tests"""
    print("🧪 Running Task Manager Tests...")
    print("=" * 40)
    
    # Create test suite
    suite = unittest.TestSuite()
    suite.addTest(unittest.makeSuite(TestTask))
    suite.addTest(unittest.makeSuite(TestTaskManager))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print results
    print("\n" + "=" * 40)
    if result.wasSuccessful():
        print("✅ All tests passed! The code is working correctly.")
    else:
        print("❌ Some tests failed. Check the code for issues.")
        print(f"Failures: {len(result.failures)}")
        print(f"Errors: {len(result.errors)}")
    
    return result.wasSuccessful()


if __name__ == "__main__":
    run_tests()