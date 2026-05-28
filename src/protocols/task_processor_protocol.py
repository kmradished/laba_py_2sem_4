from typing import Protocol, runtime_checkable
from src.models.task import Task


@runtime_checkable
class TaskProcessor(Protocol):
     async def process(self, task: Task) -> None:
        ...
