import pytest
import os
from src.services.task_service import TaskService
from src.models.task import Task
from src.data import DATA_FILE # Only import DATA_FILE

@pytest.fixture(autouse=True)
def setup_teardown():
    """Fixture to remove data file before and after each test."""
    # Setup: remove file if it exists
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)
    
    yield
    
    # Teardown: remove file if it exists
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)

@pytest.fixture
def task_service():
    """Returns a TaskService instance."""
    return TaskService()


def test_add_task(task_service: TaskService):
    task = task_service.add_task("Test Task")
    assert task.description == "Test Task"
    assert task.completed is False
    assert task.id == 1
    # Create a new service instance to load from file
    new_service = TaskService()
    assert new_service.get_task_by_id(1) == task

def test_get_all_tasks(task_service: TaskService):
    task1 = task_service.add_task("Task 1")
    task2 = task_service.add_task("Task 2")
    # Create a new service instance to load from file
    new_service = TaskService()
    loaded_tasks = new_service.get_all_tasks()
    assert len(loaded_tasks) == 2
    assert task1 in loaded_tasks
    assert task2 in loaded_tasks

def test_get_task_by_id(task_service: TaskService):
    task = task_service.add_task("Test Task")
    # Create a new service instance to load from file
    new_service = TaskService()
    retrieved_task = new_service.get_task_by_id(task.id)
    assert retrieved_task == task

def test_get_task_by_id_not_found(task_service: TaskService):
    assert task_service.get_task_by_id(999) is None

def test_update_task(task_service: TaskService):
    task = task_service.add_task("Test Task")
    task_service.update_task(task.id, "Updated Task")
    # Create a new service instance to load from file
    new_service = TaskService()
    updated_task = new_service.get_task_by_id(task.id)
    assert updated_task.description == "Updated Task"

def test_update_task_not_found(task_service: TaskService):
    assert task_service.update_task(999, "Not Found") is None

def test_mark_task_as_complete(task_service: TaskService):
    task = task_service.add_task("Test Task")
    task_service.mark_task_as_complete(task.id)
    # Create a new service instance to load from file
    new_service = TaskService()
    completed_task = new_service.get_task_by_id(task.id)
    assert completed_task.completed is True

def test_mark_task_as_complete_not_found(task_service: TaskService):
    assert task_service.mark_task_as_complete(999) is None

def test_delete_task(task_service: TaskService):
    task = task_service.add_task("Test Task")
    assert task_service.delete_task(task.id) is True
    # Create a new service instance to load from file
    new_service = TaskService()
    assert new_service.get_task_by_id(task.id) is None

def test_delete_task_not_found(task_service: TaskService):
    assert task_service.delete_task(999) is False