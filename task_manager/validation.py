from datetime import datetime


def validate_len(value):
    return isinstance(value, str) and len(value.strip()) > 0


def is_valid_task(value):
    return validate_len(value)


def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        return False