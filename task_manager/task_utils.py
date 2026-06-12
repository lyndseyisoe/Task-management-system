def add_task(tasks, name):
    tasks.append({
        "name": name,
        "completed": False
    })
    return "Task added successfully"


def mark_task_complete(tasks, task_id):
    if 0 <= task_id < len(tasks):
        tasks[task_id]["completed"] = True
        return "Task marked as complete"
    return "Invalid task ID"


def get_pending_tasks(tasks):
    return [task for task in tasks if task["completed"] is False]


def get_completed_tasks(tasks):
    return [task for task in tasks if task["completed"] is True]