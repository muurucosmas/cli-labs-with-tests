# Project Management CLI

A simple Python command-line tool for managing users, projects, and tasks with JSON storage.

## Project Structure

```text
project-management-cli/
├── main.py
├── README.md
├── Pipfile
├── Pipfile.lock
├── .gitignore
├── models/
│   ├── __init__.py
│   ├── person.py
│   ├── user.py
│   ├── project.py
│   └── task.py
├── utils/
│   ├── __init__.py
│   └── storage.py
├── data/
│   └── database.json
└── tests/
    ├── test_user.py
    ├── test_project.py
    ├── test_task.py
    └── test_cli.py


## Setup

**Option 1: Using Pipenv**
1. Install dependencies:
   ```bash
   pipenv install --dev

###Activate the virtual environment:
pipenv shell
###Run the CLI commands
Make sure your virtual environment is active (if using Pipenv, run pipenv shell first, or prefix each command with pipenv run):
# Add a user
python main.py add-user --name "Alice" --email "alice@example.com"

# List all users
python main.py list-users

# Add a project for that user
python main.py add-project --user "Alice" --title "CLI App" --description "Task tracker" --due-date "2026-12-31"

# List projects (optionally filter by user)
python main.py list-projects --user "Alice"

# Add a task to the project
python main.py add-task --project "CLI App" --title "Write tests" --assigned-to "Alice"

# Mark a task as complete
python main.py complete-task --project "CLI App" --title "Write tests"