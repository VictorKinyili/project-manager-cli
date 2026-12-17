class Project:
    """Represents a project assigned to a specific user."""

    _id_counter = 1

    def __init__(self, title: str, description: str, due_date: str, owner_name: str, project_id: int = None):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.owner_name = owner_name
        if project_id is not None:
            self.id = project_id
            if project_id >= Project._id_counter:
                Project._id_counter = project_id + 1
        else:
            self.id = Project._id_counter
            Project._id_counter += 1
        self.tasks = []

    @property
    def title(self) -> str:
        """Get the project title."""
        return self._title

    @title.setter
    def title(self, value: str):
        """Ensure project title is not blank."""
        if not value or not value.strip():
            raise ValueError("Project title cannot be empty.")
        self._title = value.strip()

    def add_task(self, task):
        """Attach a Task object to this project."""
        if task not in self.tasks:
            self.tasks.append(task)

    def to_dict(self) -> dict:
        """Serialize Project object to a dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "owner_name": self.owner_name,
        }

    @classmethod
    def from_dict(cls, data: dict):
        """Reconstruct a Project instance from a dictionary."""
        return cls(
            title=data["title"],
            description=data.get("description", ""),
            due_date=data.get("due_date", "TBD"),
            owner_name=data["owner_name"],
            project_id=data["id"],
        )

    @classmethod
    def reset_counter(cls):
        """Reset class ID counter."""
        cls._id_counter = 1

    def __str__(self) -> str:
        return f"[{self.id}] {self.title} (Owner: {self.owner_name} | Due: {self.due_date})"