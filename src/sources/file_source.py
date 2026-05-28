from src.models.task import Task
from typing import List


class FileSource:
    def __init__(self, filepath: str) -> None:
        self.filepath = filepath

    def get_tasks(self) -> List[Task]:
        try:
            with open(self.filepath, 'r', encoding='utf-8') as file:
                tasks: List[Task] = []
                for line in file:
                    parts = line.strip().split(',')
                    if len(parts)!=4:
                        print(f"Неверный формат строки: {line.strip()}. Ожидается 4 части, разделённые запятыми.")
                        continue
                    task = Task(
                        id=parts[0].strip(),
                        description=parts[1].strip(),
                        priority=int(parts[2].strip()),
                        status=parts[3].strip()
                    )
                    tasks.append(task)
                return tasks

        except FileNotFoundError:
            print(f"Файл {self.filepath} не найден. Возвращаю тестовые задачи.")
            return [
                Task("1", "тест1", 3, "new"),
                Task("2", "тест2", 2, "new"),
                Task("3", "тест3", 4, "new")
            ]
