import json
from src.models.task import Task

DATA_FILE = "tasks.json"

def load_tasks() -> tuple[dict[int, Task], int]:
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            tasks_data = data.get("tasks", {})
            loaded_tasks = {}
            for task_id, task_info in tasks_data.items():
                loaded_tasks[int(task_id)] = Task(**task_info)
            next_id = data.get("next_id", 1)
            return loaded_tasks, next_id
    except (FileNotFoundError, json.JSONDecodeError):
        return {}, 1

def save_tasks(tasks_to_save: dict[int, Task], next_id_to_save: int):
    with open(DATA_FILE, "w") as f:
        tasks_data = {task_id: task.__dict__ for task_id, task in tasks_to_save.items()}
        data = {"tasks": tasks_data, "next_id": next_id_to_save}
        json.dump(data, f, indent=4)