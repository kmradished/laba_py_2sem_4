import asyncio
from src.models.task import Task
from src.sources.file_source import FileSource
from src.sources.generate_source import Generate
from src.sources.api_source import ApiSource
from src.processors.async_executor import AsyncTaskExecutor

class NewProcessor:
    """обработчик для нзадач со статусом 'new'"""
    async def process(self, task: Task) -> None:
        print(f"начало обработки задачи {task.id} со статусом {task.status}")
        await asyncio.sleep(2)
        task.status = 'completed'
        print(f"задача {task.id} обработана")

class ProgressProcessor:
    """обработчик для нзадач со статусом 'in_progress'"""
    async def process(self, task: Task) -> None:
        print(f"начало обработки задачи {task.id} со статусом {task.status}")
        await asyncio.sleep(1)
        task.status='completed'
        print(f"задача {task.id} обработана")

async def main() -> None:
    """
    главная корутина
    служит точкой входа: собирает задачи из разных источников, 
    регистрирует обработчики и запускает асинхронных воркеров.
    """

    file_source = FileSource("data/tasks.txt")
    gen_source = Generate(5)
    api_source = ApiSource()

    all_task: list[Task]= []
    all_task.extend(file_source.get_tasks())
    all_task.extend(gen_source.get_tasks())
    all_task.extend(api_source.get_tasks())

    print(f"всего загружено {len(all_task)} задач")

    async with AsyncTaskExecutor() as executor:
        executor.register_processor("new", NewProcessor())
        executor.register_processor("in_progress", ProgressProcessor())
        for task in all_task:
            await executor.queue.put(task)
        print(f"все задачи ({executor.queue.qsize()}) добавлены в асинхронную очередь")

        workers: list[asyncio.Task]=[]
        for _ in range(2):
            workers.append(asyncio.create_task(executor.start()))

        await executor.queue.join()
        for w in workers:
            w.cancel()


if __name__ == "__main__":
    asyncio.run(main())