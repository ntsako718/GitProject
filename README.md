#### Simple Task Manager

A beginner-friendly task management application built for Git workflow training.

## Features
- Add new tasks
- Mark tasks as complete
- List all tasks
- Simple file-based storage

## Setup
1. Clone this repository
2. Run the application: `python main.py`
3. Run tests: `python -m pytest tests/` or `python tests/test_tasks.py`

## Requirements
- Python 3.6+
- No external dependencies required

## Git Training Exercise

This project is designed for team collaboration training. Each team member should work on different features in separate branches:

### Team Member 1: Feature Branch `feature/priority-system`
**Task: Add task priority functionality**
- Modify `task_manager.py` to include priority levels (High, Medium, Low)
- Update the `add_task` method to accept a priority parameter
- Modify the `list_tasks` method to show priorities
- Update README.md to document the new priority feature

### Team Member 2: Feature Branch `feature/task-categories`
**Task: Add task categories**
- Modify `task_manager.py` to include task categories (Work, Personal, Shopping, etc.)
- Update the `add_task` method to accept a category parameter
- Add a new method `list_tasks_by_category` in `task_manager.py`
- Update the main menu in `main.py` to include category filtering

### Team Member 3: Feature Branch `feature/improved-ui`
**Task: Improve user interface and fix bugs**
- Enhance the menu display in `main.py` with better formatting
- Add input validation in `utils.py`
- Fix the bug in the task completion feature (intentionally left broken)
- Update README.md with better usage instructions and examples

### Intentional Conflicts for Training
- All team members will modify README.md (Features section) - **merge conflict practice**
- Team members 1 and 2 will both modify the `Task` class in `task_manager.py` - **code conflict practice**
- Team members 2 and 3 will both update `main.py` menu options - **UI conflict practice**

## Usage
```bash
python main.py
