import pytest
from models.user import User
from models.project import Project
from models.task import Task


def setup_function():
    User.reset_counter()
    Project.reset_counter()
    Task.reset_counter()


def test_user_inheritance_and_validation():
    user = User("Alex", "alex@example.com")
    assert user.id == 1
    assert user.name == "Alex"
    with pytest.raises(ValueError):
        User("", "bad-email")


def test_project_and_task_relationships():
    user = User("Alex", "alex@example.com")
    proj = Project("CLI Tool", "Desc", "2026-12-31", user.name)
    user.add_project(proj)

    task = Task("Write tests", proj.title, assigned_to="Alex")
    proj.add_task(task)
    task.mark_complete()

    assert len(user.projects) == 1
    assert len(proj.tasks) == 1
    assert task.status == "Completed"