from models.project import Project


def test_project_creation_and_task():
    project = Project("CLI App", "Task tracker", "2026-12-31", "Alice")
    project.add_task("Write tests")
    assert project.title == "CLI App"
    assert project.tasks == ["Write tests"]