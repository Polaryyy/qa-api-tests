
def create_reminder(title, minutes_before):

    if not isinstance(title, str):
        raise ValueError("Title must be a string")

    title = title.strip()

    if not title:
        raise ValueError("Title cannot be empty")

    if len(title) > 50:
        raise ValueError("Title must not exceed 50 characters")

    if type(minutes_before) is not int:
        raise ValueError("Minutes must be an integer")

    if minutes_before < 0 or minutes_before > 10080:
        raise ValueError("Minutes must be between 0 and 10080")

    return {
        "title": title,
        "minutes_before": minutes_before,
        "status": "created"
    }
