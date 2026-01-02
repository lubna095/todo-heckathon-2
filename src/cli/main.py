from src.services.task_service import TaskService
from src.models.task import Task
import os

def display_menu():
    print("\n--- To-Do App Menu ---")
    print("----------------------")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Update Task")
    print("4. Mark Task as Complete")
    print("5. Delete Task")
    print("6. Exit")
    print("----------------------")
    print("----------------------")

def main():
    task_service = TaskService()
    
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            description = input("Enter task description: ").strip()
            if description:
                task = task_service.add_task(description)
                print(f"Task '{task.description}' added with ID: {task.id}")
            else:
                print("Task description cannot be empty.")
        
        elif choice == '2':
            tasks = task_service.get_all_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                for task in tasks:
                    status = "Done" if task.completed else "Not Done"
                    print(f"[{task.id}] {task.description} - {status}")
        
        elif choice == '3':
            try:
                task_id = int(input("Enter the ID of the task to update: ").strip())
                description = input("Enter new task description: ").strip()
                if description:
                    task = task_service.update_task(task_id, description)
                    if task:
                        print(f"Task {task_id} updated to '{task.description}'.")
                    else:
                        print(f"Task with ID {task_id} not found.")
                else:
                    print("Task description cannot be empty.")
            except ValueError:
                print("Invalid task ID. Please enter a number.")
        
        elif choice == '4':
            try:
                task_id = int(input("Enter the ID of the task to mark as complete: ").strip())
                task = task_service.mark_task_as_complete(task_id)
                if task:
                    print(f"Task {task_id} marked as complete.")
                else:
                    print(f"Task with ID {task_id} not found.")
            except ValueError:
                print("Invalid task ID. Please enter a number.")

        elif choice == '5':
            try:
                task_id = int(input("Enter the ID of the task to delete: ").strip())
                if task_service.delete_task(task_id):
                    print(f"Task {task_id} deleted.")
                else:
                    print(f"Task with ID {task_id} not found.")
            except ValueError:
                print("Invalid task ID. Please enter a number.")

        elif choice == '6':
            print("Exiting To-Do App. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()