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
