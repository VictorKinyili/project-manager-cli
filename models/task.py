class Task:
    """Represents a task belonging to a project and assigned to a user."""

    _id_counter = 1

    def __init__(self, title: str, project_title: str, assigned_to: str = "Unassigned", status: str = "Pending", task_id: int = None):
        self.title = title
        self.project_title = project_title
        self.assigned_to = assigned_to
        self.status = status
        if task_id is not None:
            self.id = task_id
            if task_id >= Task._id_counter:
                Task._id_counter = task_id + 1
        else:
            self.id = Task._id_counter
            Task._id_counter += 1

    @property
    def status(self) -> str:
        """Get task completion status."""
        return self._status

    @status.setter
    def status(self, value: str):
        """Validate task status."""
        allowed = {"Pending", "In Progress", "Completed"}
        if value not in allowed:
            raise ValueError(f"Status must be one of {allowed}")
        self._status = value

    def mark_complete(self):
        """Update task status to Completed."""
        self.status = "Completed"

    def to_dict(self) -> dict:
        """Serialize Task object to a dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "project_title": self.project_title,
            "assigned_to": self.assigned_to,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data: dict):
        """Reconstruct a Task instance from a dictionary."""
        return cls(
            title=data["title"],
            project_title=data["project_title"],
            assigned_to=data.get("assigned_to", "Unassigned"),
            status=data.get("status", "Pending"),
            task_id=data["id"],
        )

    @classmethod
    def reset_counter(cls):
        """Reset class ID counter."""
        cls._id_counter = 1

    def __str__(self) -> str:
        return f"[{self.id}] {self.title} - {self.status} (Assigned: {self.assigned_to})"