from models.main import run_cli
from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data


def setup_function():
    User.reset_counter()
    Project.reset_counter()
    Task.reset_counter()


def test_cli_end_to_end_workflow(tmp_path):
    db_file = str(tmp_path / "test_db.json")

    run_cli(["add-user", "--name", "Alex", "--email", "alex@test.com"], db_path=db_file)
    run_cli(["add-project", "--user", "Alex", "--title", "CLI Tool"], db_path=db_file)
    run_cli(["add-task", "--project", "CLI Tool", "--title", "Implement add-task"], db_path=db_file)
    run_cli(["complete-task", "--id", "1"], db_path=db_file)

    users, projects, tasks = load_data(db_file)
    assert len(users) == 1
    assert len(projects) == 1
    assert len(tasks) == 1
    assert tasks[0].status == "Completed"