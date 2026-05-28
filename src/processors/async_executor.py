import asyncio
from src.protocols.task_processor_protocol import TaskProcessor
from src.models.task import Task

class AsyncTaskExecutor():
    """
    асинхронный исполнитель задач

    управляет асинхронной очередью задач, извлекает их и передает 
    соответствующим обработчикам (TaskProcessor) в зависимости от статуса задачи.
    поддерживает протокол асинхронного контекстного менеджера
    """

    def __init__(self) -> None:
        
        self.queue : asyncio.Queue[Task] = asyncio.Queue()
        self._processors : dict[str, TaskProcessor]={}

    async def __aenter__(self):
        print('исполнитель запускается')
        return self
    
    async def __aexit__(self, exc_type, exc, tb) -> None:
        if exc_type is not None: 
            print(f'исполитель завершил работу из-за ошибки {exc_type}')
        else:
            print('исполнитель завершил работу успешно')
    
    def register_processor(self, status: str, processor: TaskProcessor)-> None:
        self._processors[status]=processor

    async def start(self) -> None:
        while True:
            task = await self.queue.get()
            print(f"взята задача {task.id} со статусом '{task.status}'")

            processor=self._processors.get(task.status)
            if processor is not None:
                try:
                    await processor.process(task)
                except Exception as e:
                    print(f"[ошибка] не удалось обработать задачу {task.id}: {e}")
            else:
                print(f"нет процессора для статуса '{task.status}")

            self.queue.task_done()