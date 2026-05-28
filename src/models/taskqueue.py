from src.models.task import Task
from typing import Iterator

class TaskQueue:
    """Очередь задач, которая поддерживает итерацию и ленивые фильтры (можно чекать длинну и добавлять task)."""
    def __init__(self, tasks: list[Task]) -> None:
        self._tasks = list(tasks)

    def __iter__(self) -> Iterator[Task]:
        return iter(self._tasks)

    def __len__(self) -> int:
        return len(self._tasks)
    
    def add_task(self, task: Task) -> None:
        self._tasks.append(task)

    def filter_by_status(self, status: str) -> Iterator[Task]:
        for task in self._tasks:
            if task.status == status:
                yield task

    def filter_by_priority(self, priority: int) -> Iterator[Task]:
        for task in self._tasks:
                if task.priority == priority:
                    yield task
    
    def __contains__(self, task: Task) -> bool:
        return task in self._tasks