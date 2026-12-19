from models.person import Person


class User(Person):
    def __init__(self, name, email,projects=None):
        super().__init__(name, email)
        self.projects = projects if projects is not None else []

    def add_project(self, project_title: str):
        if project_title not in self.projects:
            self.projects.append(project_title)

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
            "projects": self.projects,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            name=data["name"],
            email=data["email"],
            projects=data.get("projects", []),
        )

    def __str__(self):
        return f"User: {super().__str__()} | Projects: {len(self.projects)}"