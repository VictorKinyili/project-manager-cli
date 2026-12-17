import argparse
import sys
from rich.console import Console
from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data, DEFAULT_DB_PATH
from utils.helpers import (
    find_user_by_name,
    find_project_by_title,
    find_task_by_id,
    display_users,
    display_projects,
    display_tasks,
)

console = Console()


def build_parser() -> argparse.ArgumentParser:
    """Configure argparse CLI subcommands and options."""
    parser = argparse.ArgumentParser(
        prog="project-manager",
        description="Command-Line Project Management Tool for developers.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True, help="Available commands")
    
    p_add_user = subparsers.add_parser("add-user", help="Create a new user")
    p_add_user.add_argument("--name", required=True, help="User's full name")
    p_add_user.add_argument("--email", default="user@example.com", help="User's email address")

    subparsers.add_parser("list-users", help="Display all registered users")

    p_add_proj = subparsers.add_parser("add-project", help="Add a project to a user")
    p_add_proj.add_argument("--user", required=True, help="Name of the project owner")
    p_add_proj.add_argument("--title", required=True, help="Project title")
    p_add_proj.add_argument("--description", default="No description provided", help="Project description")
    p_add_proj.add_argument("--due-date", default="TBD", help="Project due date (YYYY-MM-DD)")

    p_list_proj = subparsers.add_parser("list-projects", help="List all projects or filter by user")
    p_list_proj.add_argument("--user", help="Filter projects assigned to a specific user")

    p_search_proj = subparsers.add_parser("search-projects", help="Search projects by keyword")
    p_search_proj.add_argument("--query", required=True, help="Keyword to search in project titles")

    p_add_task = subparsers.add_parser("add-task", help="Add a task to an existing project")
    p_add_task.add_argument("--project", required=True, help="Target project title")
    p_add_task.add_argument("--title", required=True, help="Task title")
    p_add_task.add_argument("--assigned-to", default="Unassigned", help="Contributor name assigned to task")

    p_list_tasks = subparsers.add_parser("list-tasks", help="List all tasks or filter by project")
    p_list_tasks.add_argument("--project", help="Filter tasks by project title")

    p_comp_task = subparsers.add_parser("complete-task", help="Mark a task as completed")
    p_comp_task.add_argument("--id", type=int, required=True, help="Numeric ID of the task")

    return parser


def run_cli(argv=None, db_path: str = DEFAULT_DB_PATH):
    """Parse arguments, execute the requested command, and persist changes."""
    parser = build_parser()
    args = parser.parse_args(argv)
    users, projects, tasks = load_data(db_path)

    try:
        if args.command == "add-user":
            if find_user_by_name(users, args.name):
                console.print(f"[red]Error: User '{args.name}' already exists.[/red]")
                return
            new_user = User(name=args.name, email=args.email)
            users.append(new_user)
            save_data(users, projects, tasks, db_path)
            console.print(f"[green]User created:[/green] {new_user}")

        elif args.command == "list-users":
            display_users(users)

        elif args.command == "add-project":
            owner = find_user_by_name(users, args.user)
            if not owner:
                console.print(f"[red]Error: User '{args.user}' not found. Create the user first.[/red]")
                return
            if find_project_by_title(projects, args.title):
                console.print(f"[red]Error: Project '{args.title}' already exists.[/red]")
                return
            new_proj = Project(
                title=args.title,
                description=args.description,
                due_date=args.due_date,
                owner_name=owner.name,
            )
            owner.add_project(new_proj)
            projects.append(new_proj)
            save_data(users, projects, tasks, db_path)
            console.print(f"[green]Project created:[/green] {new_proj}")

        elif args.command == "list-projects":
            if args.user:
                owner = find_user_by_name(users, args.user)
                if not owner:
                    console.print(f"[red]Error: User '{args.user}' not found.[/red]")
                    return
                display_projects(owner.projects, heading=f"Projects for {owner.name}")
            else:
                display_projects(projects)

        elif args.command == "search-projects":
            matches = [p for p in projects if args.query.lower() in p.title.lower()]
            display_projects(matches, heading=f"Search Results for '{args.query}'")

        elif args.command == "add-task":
            project = find_project_by_title(projects, args.project)
            if not project:
                console.print(f"[red]Error: Project '{args.project}' not found.[/red]")
                return
            new_task = Task(
                title=args.title,
                project_title=project.title,
                assigned_to=args.assigned_to,
            )
            project.add_task(new_task)
            tasks.append(new_task)
            save_data(users, projects, tasks, db_path)
            console.print(f"[green]Task added:[/green] {new_task}")

        elif args.command == "list-tasks":
            if args.project:
                project = find_project_by_title(projects, args.project)
                if not project:
                    console.print(f"[red]Error: Project '{args.project}' not found.[/red]")
                    return
                display_tasks(project.tasks, heading=f"Tasks for {project.title}")
            else:
                display_tasks(tasks)

        elif args.command == "complete-task":
            task = find_task_by_id(tasks, args.id)
            if not task:
                console.print(f"[red]Error: Task ID {args.id} not found.[/red]")
                return
            task.mark_complete()
            save_data(users, projects, tasks, db_path)
            console.print(f"[green]Task marked complete:[/green] {task}")

    except ValueError as err:
        console.print(f"[red]Validation Error:[/red] {err}")


if __name__ == "__main__":
    run_cli(sys.argv[1:])