from datetime import datetime
from typing import Optional

from src.models.descriptor import DescriptionDescriptor
from src.models.descriptor import PriorityDescriptor
from src.models.descriptor import StatusDescriptor
from src.models.descriptor import IdDescriptor
from src.models.descriptor import CreatedYearDescriptor

class Task:
    description = DescriptionDescriptor()
    priority = PriorityDescriptor()
    status = StatusDescriptor()
    id = IdDescriptor()

    created_year = CreatedYearDescriptor()

    def __init__(self, id: str, description: str, priority: int, status: str, time_created: Optional[datetime] = None) -> None:
        self.id=id
        self.description=description
        self.priority=priority
        self.status=status
        self._time_created=time_created or datetime.now()
        
    @property
    def is_completed(self) -> bool:
        return self.status == "completed"
    
    @property
    def time_created(self) -> datetime:
        return self._time_created
    
    @property
    def is_high_priority(self) -> bool:
        return self.priority >= 4
    
    def __repr__(self) -> str:
        return (
            f"Task(id='{self.id}', description='{self.description}', "
            f"priority={self.priority}, status='{self.status}', "
            f"time_created='{self.time_created}')"
        )