class Task:
    VALID_STATUSES = ("pending", "complete")

    def __init__(
        self,
        title,
        project,
        assigned_to,
        status = "pending",
    ):
        self.title = title
        self.project = project
        self.assigned_to = assigned_to
        self.status = status

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value not in self.VALID_STATUSES:
            raise ValueError(f"Status must be one of {self.VALID_STATUSES}")
        self._status = value

    def mark_complete(self):
        self.status = "complete"

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "project": self.project,
            "assigned_to": self.assigned_to,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data["title"],
            project=data["project"],
            assigned_to=data["assigned_to"],
            status=data.get("status", "pending"),
        )

    def __str__(self):
        return f"[{self.status.upper()}] {self.title} (Project: {self.project}, Assigned to: {self.assigned_to})"