from src.models.task import Task
from typing import List, Dict


class ApiSource:
    def __init__(self) -> None:
        self._data: List[Dict[str, str | int]] = [
            {"id": 1, "description": "Помыть посуду", "priority": 3, "status": "new"},
            {"id": 2, "description": "Сходить в магазин", "priority": 2, "status": "new"},
            {"id": 3, "description": "Сделать дз", "priority": 4, "status": "new"},
        ]

    def get_tasks(self) -> List[Task]:
        tasks: List[Task] = []
        for item in self._data:
            task = Task(
                id=str(item["id"]),
                description=item["description"],
                priority=item["priority"],
                status=item["status"],
            )
            tasks.append(task)
        return tasks
