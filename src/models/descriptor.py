from typing import Any, Optional, Type

from src.models.exceptions import InvalidDescriptionError
from src.models.exceptions import InvalidPriorityError
from src.models.exceptions import InvalidStatusError
from src.models.exceptions import InvalidIdError

class DescriptionDescriptor:
    def __set_name__(self, owner: Type[object], name: str) -> None:
        self._name = name

    def __get__(self, instance: Optional[object], owner: Type[object]) -> Any:
        if instance is None:
            return self
        return instance.__dict__[self._name]

    def __set__(self, instance: object, value: Any) -> None:
        if not isinstance(value, str):
            raise InvalidDescriptionError("Описание должно быть строкой.")
        if not value.strip():
            raise InvalidDescriptionError("Описание не может быть пустым.")
        instance.__dict__[self._name] = value.strip()

class PriorityDescriptor:
    def __set_name__(self, owner: Type[object], name: str) -> None:
        self._name = name
    
    def __get__(self, instance: Optional[object], owner: Type[object]) -> Any:
        if instance is None:
            return self
        return instance.__dict__[self._name]
    
    def __set__(self, instance: object, value: Any) -> None:
        if not isinstance(value, int):
            raise InvalidPriorityError("Приоритет должен быть целым числом.")
        if value < 1 or value > 5:
            raise InvalidPriorityError("Приоритет должен быть от 1 до 5.")
        instance.__dict__[self._name] = value

class StatusDescriptor:
    def __set_name__(self, owner: Type[object], name: str) -> None:
        self._name = name
    
    def __get__(self, instance: Optional[object], owner: Type[object]) -> Any:
        if instance is None:
            return self
        return instance.__dict__[self._name]
    
    def __set__(self, instance: object, value: Any) -> None:
        if not isinstance(value, str):
            raise InvalidStatusError("Статус должен быть строкой.")
        valid_statuses = {"new", "in_progress", "completed"}
        if value not in valid_statuses:
            raise InvalidStatusError(f"Статус должен быть одним из: {', '.join(valid_statuses)}.")
        instance.__dict__[self._name] = value

class IdDescriptor:
    def __set_name__(self, owner: Type[object], name: str) -> None:
        self._name = name
    
    def __get__(self, instance: Optional[object], owner: Type[object]) -> Any:
        if instance is None:
            return self
        return instance.__dict__[self._name]
    
    def __set__(self, instance: object, value: Any) -> None:
        if not isinstance(value, str):
            raise InvalidIdError("Идентификатор должен быть строкой.")
        if not value.strip():
            raise InvalidIdError("Идентификатор не может быть пустым.")
        instance.__dict__[self._name] = value.strip()

class CreatedYearDescriptor:
    def __get__(self, instance: Optional[object], owner: Type[object]) -> Any:
        if instance is None:
            return self
        return instance.time_created.year
    
    