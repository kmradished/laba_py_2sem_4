import pytest
import tempfile
import os
import asyncio

from src.models.task import Task
from src.processors.task_processor import TaskProcessor
from src.processors.async_executor import AsyncTaskExecutor


@pytest.fixture
def temp_file():
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", delete=False) as f:
        f.write("1, купить хлеб, 3, new\n")
        f.write("2, позвонить брату, 4, in_progress\n")
        f.write("3, вынести мусор, 1, completed\n")
        path = f.name
    yield path
    os.unlink(path)


@pytest.fixture
def processor():
    return TaskProcessor()

class MockProcessor:
    def __init__(self):
        self.processed_tasks = []

    async def process(self, task: Task) -> None:
        self.processed_tasks.append(task)
        await asyncio.sleep(0.01)

@pytest.mark.asyncio
async def test_async_executor_registration():
    """тестируем, что исполнитель правильно регистрирует обработчики"""
    executor = AsyncTaskExecutor()
    processor = MockProcessor()
    
    executor.register_processor("new", processor)
    
    assert "new" in executor._processors
    assert executor._processors["new"] == processor

@pytest.mark.asyncio
async def test_async_executor_processing():
    """тестируем полный цикл асинхронной обработки задачи"""
    task1 = Task("1", "тест 1", 3, "new")
    task2 = Task("2", "тест 2", 4, "new")
    processor = MockProcessor()

    async with AsyncTaskExecutor() as executor:
        executor.register_processor("new", processor)

        await executor.queue.put(task1)
        await executor.queue.put(task2)

        worker = asyncio.create_task(executor.start())

        await executor.queue.join()

        worker.cancel()

    assert len(processor.processed_tasks) == 2
    assert processor.processed_tasks[0].id == "1"
    assert processor.processed_tasks[1].id == "2"

@pytest.mark.asyncio
async def test_async_executor_unregistered_status(capsys):
    """тестируем поведение, когда для задачи нет процессора"""
    task = Task("1", "тест", 3, "completed")
    
    async with AsyncTaskExecutor() as executor:
        await executor.queue.put(task)
        
        worker = asyncio.create_task(executor.start())
        await executor.queue.join()
        worker.cancel()

    captured = capsys.readouterr()
    assert "нет процессора для статуса" in captured.out.lower()