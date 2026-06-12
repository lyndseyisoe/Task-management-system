def validate_task_name(name):
    return isinstance(name, str) and len(name.strip()) > 0


def validate_task_id(task_id, tasks):
    return isinstance(task_id, int) and 0 <= task_id < len(tasks)