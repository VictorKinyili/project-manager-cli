from rich.console import Console
from rich.table import Table

console = Console()


def find_user_by_name(users: list, name: str):
    """Find a User object by case-insensitive name."""
    for user in users:
        if user.name.lower() == name.strip().lower():
            return user
    return None


def find_project_by_title(projects: list, title: str):
    """Find a Project object by case-insensitive title."""
    for project in projects:
        if project.title.lower() == title.strip().lower():
            return project
    return None


def find_task_by_id(tasks: list, task_id: int):
    """Find a Task object by numeric ID."""
    for task in tasks:
        if task.id == task_id:
            return task
    return None


def display_users(users: list):
    """Render a Rich table of all users."""
    if not users:
        console.print("[yellow]No users found.[/yellow]")
        return

    table = Table(title="Registered Users")
    table.add_column("ID", style="cyan", justify="right")
    table.add_column("Name", style="bold white")
    table.add_column("Email", style="green")
    table.add_column("Projects", justify="center")

    for u in users:
        table.add_row(str(u.id), u.name, u.email, str(len(u.projects)))
    console.print(table)


def display_projects(projects: list, heading: str = "Projects"):
    """Render a Rich table of projects."""
    if not projects:
        console.print("[yellow]No projects found.[/yellow]")
        return

    table = Table(title=heading)
    table.add_column("ID", style="cyan", justify="right")
    table.add_column("Title", style="bold white")
    table.add_column("Owner", style="magenta")
    table.add_column("Due Date", style="yellow")
    table.add_column("Tasks", justify="center")
    table.add_column("Description")

    for p in projects:
        table.add_row(str(p.id), p.title, p.owner_name, p.due_date, str(len(p.tasks)), p.description)
    console.print(table)


def display_tasks(tasks: list, heading: str = "Tasks"):
    """Render a Rich table of tasks."""
    if not tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return

    table = Table(title=heading)
    table.add_column("ID", style="cyan", justify="right")
    table.add_column("Task Title", style="bold white")
    table.add_column("Project", style="blue")
    table.add_column("Assigned To", style="magenta")
    table.add_column("Status", style="green")

    for t in tasks:
        status_style = "green" if t.status == "Completed" else "yellow"
        table.add_row(str(t.id), t.title, t.project_title, t.assigned_to, f"[{status_style}]{t.status}[/{status_style}]")
    console.print(table)