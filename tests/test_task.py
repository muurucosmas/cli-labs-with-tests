from models.task import Task


def test_task_mark_complete():
    task = Task("Write tests", "CLI App", "Alice")
    assert task.status == "pending"
    task.mark_complete()
    assert task.status == "complete"