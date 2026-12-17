class Person:
    """Base class representing a person with basic contact details."""

    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email

    @property
    def name(self) -> str:
        """Get the person's name."""
        return self._name

    @name.setter
    def name(self, value: str):
        """Validate and set the person's name."""
        if not value or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def email(self) -> str:
        """Get the person's email."""
        return self._email

    @email.setter
    def email(self, value: str):
        """Validate and set the person's email."""
        if "@" not in value:
            raise ValueError("Invalid email address.")
        self._email = value.strip()

    def __repr__(self) -> str:
        return f"Person(name='{self.name}', email='{self.email}')"