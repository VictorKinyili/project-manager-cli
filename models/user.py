from models.person import Person


class User(Person):
    """Represents a system user who can own multiple projects."""

    _id_counter = 1

    def __init__(self, name: str, email: str, user_id: int = None):
        super().__init__(name, email)
        if user_id is not None:
            self.id = user_id
            if user_id >= User._id_counter:
                User._id_counter = user_id + 1
        else:
            self.id = User._id_counter
            User._id_counter += 1
        self.projects = []

    def add_project(self, project):
        """Associate a Project instance with this user."""
        if project not in self.projects:
            self.projects.append(project)

    def to_dict(self) -> dict:
        """Serialize User object to a dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
        }

    @classmethod
    def from_dict(cls, data: dict):
        """Reconstruct a User instance from a dictionary."""
        return cls(
            name=data["name"],
            email=data["email"],
            user_id=data["id"],
        )

    @classmethod
    def reset_counter(cls):
        """Reset class ID counter (useful for testing)."""
        cls._id_counter = 1

    def __str__(self) -> str:
        return f"[{self.id}] {self.name} ({self.email})"