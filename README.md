# Project Manager CLI

A Python command-line application for managing users, projects, and tasks with local JSON persistence and rich terminal formatting.

## Setup Instructions

1. Clone the repository:
   ```bash
   git clone https://github.com<YOUR_USERNAME>/project-manager-cli.git
   cd project-manager-cli
   ```
2. Install dependencies using Pipenv:
   ```bash
   pipenv install
   ```

## How to Run CLI Commands

Run commands through `pipenv run python main.py <command>`:

- **Add a user:**
  ```bash
  pipenv run python main.py add-user --name "Alex" --email "alex@devteam.io"
  ```
- **List all users:**
  ```bash
  pipenv run python main.py list-users
  ```
- **Add a project to a user:**
  ```bash
  pipenv run python main.py add-project --user "Alex" --title "CLI Tool" --description "Project tracker" --due-date "2026-12-31"
  ```
- **List or search projects:**
  ```bash
  pipenv run python main.py list-projects --user "Alex"
  pipenv run python main.py search-projects --query "CLI"
  ```
- **Add a task to a project:**
  ```bash
  pipenv run python main.py add-task --project "CLI Tool" --title "Implement add-task" --assigned-to "Sam"
  ```
- **Complete a task:**
  ```bash
  pipenv run python main.py complete-task --id 1
  ```

## Running Tests

```bash
pipenv run pytest -v
```

## Features & Known Issues

- **Features:** Object-oriented design (`Person` -> `User`, `Project`, `Task`), JSON file persistence with error recovery, formatted terminal tables via `rich`, and full unit test coverage.
- **Known Issues:** User names and project titles are matched case-insensitively and must be unique.
-