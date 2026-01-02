from src.models.task import Task
from src.data import load_tasks, save_tasks

class TaskService:
    def __init__(self):
        self._tasks, self._next_id = load_tasks()

    def add_task(self, description: str) -> Task:
        task = Task(id=self._next_id, description=description)
        self._tasks[self._next_id] = task
        self._next_id += 1
        save_tasks(self._tasks, self._next_id)
        return task

    def get_all_tasks(self) -> list[Task]:
        return list(self._tasks.values())

    def get_task_by_id(self, task_id: int) -> Task | None:
        return self._tasks.get(task_id)

    def update_task(self, task_id: int, description: str) -> Task | None:
        if task_id in self._tasks:
            self._tasks[task_id].description = description
            save_tasks(self._tasks, self._next_id)
            return self._tasks[task_id]
        return None

    def mark_task_as_complete(self, task_id: int) -> Task | None:
        if task_id in self._tasks:
            self._tasks[task_id].completed = True
            save_tasks(self._tasks, self._next_id)
            return self._tasks[task_id]
        return None

    def delete_task(self, task_id: int) -> bool:
        if task_id in self._tasks:
            del self._tasks[task_id]
            save_tasks(self._tasks, self._next_id)
            return True
        return False