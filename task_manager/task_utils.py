from task_manager.validation import is_valid_task, validate_due_date


def add_task(tasks, title, description, due_date):

    if not is_valid_task(title) or not is_valid_task(description) or not validate_due_date(due_date):
        return "Invalid input"

    tasks.append({
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    })

    return "Task added successfully"


def mark_task_as_complete(tasks, index):

    if isinstance(index, int) and 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        return "Task marked as complete"

    return "Invalid task index"


def view_pending_tasks(tasks):

    pending = [t for t in tasks if not t["completed"]]

    if len(pending) == 0:
        return "No pending tasks"

    # IMPORTANT: return list ONLY (no printing)
    return [task["title"] for task in pending]


def calculate_progress(tasks):

    if len(tasks) == 0:
        return 0.0

    completed = sum(1 for t in tasks if t["completed"])
    return (completed / len(tasks)) * 100