# To-Do List App

A simple command-line to-do list application written in Python for managing your daily tasks.

## Features

- **View Tasks** - Display all your current tasks
- **Add Tasks** - Add one or multiple new tasks to your list
- **Remove Tasks** - Remove tasks by their number
- **Save Tasks** - Persist tasks to a file (`tasks.txt`)
- **Auto-load** - Tasks are automatically loaded from `tasks.txt` when the app starts

## Installation

No external dependencies required. Just ensure you have Python 3 installed.

## Usage

Run the application:

```bash
python app.py
```

### Menu Options

1. **View tasks** - Shows all tasks with numbered list
2. **Add task** - Add one or more tasks (type `quit` to stop adding)
3. **Remove task** - Remove a task by its number
4. **Save tasks** - Manually save all tasks to `tasks.txt`
5. **Quit** - Exit the application (saves automatically)

## Files

- `app.py` - Main application file
- `tasks.txt` - Stores your tasks (auto-created on first save)
- `README.md` - This file

## Example

```
Welcome to the To-Do List App, select an option:
1. View tasks
2. Add task
3. Remove task
4. Save tasks
5. Quit
Enter your choice: 1
1. Buy groceries
2. Finish project
```