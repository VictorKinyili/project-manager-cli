import json
import os
from models.user import User
from models.project import Project
from models.task import Task

DEFAULT_DB_PATH = os.path.join("data", "database.json")


def load_data(filepath: str = DEFAULT_DB_PATH) -> tuple[list[User], list[Project], list[Task]]:
    """Load users, projects, and tasks from JSON and rebuild relationships."""
    if not os.path.exists(filepath):
        return [], [], []

    try:
        with open(filepath, "r", encoding="utf-8") as file:
            raw = json.load(file)
    except (json.JSONDecodeError, OSError) as exc:
        print(f"Warning: Could not read {filepath} ({exc}). Starting with empty data.")
        return [], [], []

    users = [User.from_dict(u) for u in raw.get("users", [])]
    projects = [Project.from_dict(p) for p in raw.get("projects", [])]
    tasks = [Task.from_dict(t) for t in raw.get("tasks", [])]

    user_map = {u.name.lower(): u for u in users}
    for proj in projects:
        owner = user_map.get(proj.owner_name.lower())
        if owner:
            owner.add_project(proj)

    project_map = {p.title.lower(): p for p in projects}
    for task in tasks:
        parent_proj = project_map.get(task.project_title.lower())
        if parent_proj:
            parent_proj.add_task(task)

    return users, projects, tasks


def save_data(users: list[User], projects: list[Project], tasks: list[Task], filepath: str = DEFAULT_DB_PATH):
    """Persist users, projects, and tasks to a formatted JSON file."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    payload = {
        "users": [u.to_dict() for u in users],
        "projects": [p.to_dict() for p in projects],
        "tasks": [t.to_dict() for t in tasks],
    }
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(payload, file, indent=4)