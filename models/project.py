class Project:
    def __init__(
        self,
        title,
        description,
        due_date,
        owner
        
    ):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.owner = owner
        self.tasks = []

    def add_task(self, task_title):
        if task_title not in self.tasks:
            self.tasks.append(task_title)

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "owner": self.owner,
            "tasks": self.tasks,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data["title"],
            description=data["description"],
            due_date=data["due_date"],
            owner=data["owner"],
            tasks=data.get("tasks", []),
        )

    def __str__(self) -> str:
        return f"Project: {self.title} (Due: {self.due_date}) | Owner: {self.owner} | Tasks: {len(self.tasks)}"