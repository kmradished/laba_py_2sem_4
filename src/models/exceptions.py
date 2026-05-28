class TaskValidationError(Exception):
    """ошибка валидации задачи"""
    pass

class InvalidIdError(TaskValidationError):
    """ошибка идентификатора задачи"""
    pass

class InvalidDescriptionError(TaskValidationError):
    """ошибка описания задачи"""
    pass

class InvalidPriorityError(TaskValidationError):
    """ошибка приоритета задачи"""
    pass

class InvalidStatusError(TaskValidationError):
    """ошибка статуса задачи"""
    pass
