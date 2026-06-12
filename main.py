from task_manager.task_utils import (
    add_task,
    mark_task_complete,
    get_pending_tasks,
    get_completed_tasks
)

from task_manager.validation import (
    validate_task_name,
    validate_task_id
)


def main():
    tasks = []

    while True:
        print("\n--- TASK MANAGER ---")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Completed Tasks")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter task name: ")

            if validate_task_name(name):
                print(add_task(tasks, name))
            else:
                print("Invalid task name")

        elif choice == "2":
            try:
                task_id = int(input("Enter task ID: "))
            except ValueError:
                print("Invalid task ID")
                continue

            if validate_task_id(task_id, tasks):
                print(mark_task_complete(tasks, task_id))
            else:
                print("Invalid task ID")

        elif choice == "3":
            pending = get_pending_tasks(tasks)

            if len(pending) == 0:
                print("No pending tasks")
            else:
                for i, task in enumerate(tasks):
                    if not task["completed"]:
                        print(f"{i}. {task['name']}")

        elif choice == "4":
            completed = get_completed_tasks(tasks)

            if len(completed) == 0:
                print("No completed tasks")
            else:
                for i, task in enumerate(tasks):
                    if task["completed"]:
                        print(f"{i}. {task['name']}")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()