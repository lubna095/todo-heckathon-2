from src.models.task import Task

def test_create_task():
    task = Task(id=1, description="Test Task", completed=False)
    assert task.id == 1
    assert task.description == "Test Task"
    assert task.completed is False
