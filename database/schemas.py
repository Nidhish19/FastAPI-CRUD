def individual_data(todo) -> dict:
    return {
        "id": str(todo["_id"]),
        "title": todo.get("title"),
        "description": todo.get("description"),
        "status": todo.get("is_completed", False),
    }

def all_tasks(todos) -> list:
    return [individual_data(todo) for todo in todos]
