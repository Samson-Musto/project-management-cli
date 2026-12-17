# Project Management CLI

## Description

Project Management CLI is a Python command-line application that helps users manage projects and tasks.

Users can create accounts, add projects, create tasks, assign tasks to users, and mark tasks as completed.

## Features

- Add and list users.
- Add and list projects.
- Add and list tasks.
- Assign tasks to users and projects.
- Mark tasks as completed.
- Save information using JSON files.
- Validate user emails and project and task titles.
- Display messages using Rich.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- Argparse
- JSON
- Rich
- Pytest
- Pipenv

## Project Structure

```text
project-management-cli/
├── main.py
├── models/
│   ├── user.py
│   ├── project.py
│   └── task.py
├── utils/
│   └── storage.py
├── data/
│   ├── users.json
│   ├── projects.json
│   └── tasks.json
├── tests/
│   ├── test_user.py
│   ├── test_project.py
│   └── test_task.py
├── Pipfile
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone git@github.com:Samson-Musto/project-management-cli.git
```

Enter the project folder:

```bash
cd project-management-cli
```

Install dependencies:

```bash
pipenv install --dev
```

## How to Run

### Add a User

```bash
pipenv run python main.py add-user --name "Samson" --email "samson@gmail.com"
```

### List Users

```bash
pipenv run python main.py list-users
```

### Add a Project

```bash
pipenv run python main.py add-project --title "CLI Tool" --description "Build a management system" --due-date "2027-01-30" --user-id 1
```

### List Projects

```bash
pipenv run python main.py list-projects
```

### Add a Task

```bash
pipenv run python main.py add-task --title "Create user login" --user-id 1 --project-id 1
```

### List Tasks

```bash
pipenv run python main.py list-tasks
```

### Complete a Task

```bash
pipenv run python main.py complete-task --task-id 1
```

## Running Tests

Run all tests using:

```bash
pipenv run pytest
```

## Known Issues

- User, project, and task IDs are generated from the number of records in their JSON files.
- The application currently uses a simple command-line interface.

## Author

Samson Musto