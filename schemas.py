from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict

#Что нужно передать для создания задачи
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    due_date: Optional[date] = None
    task_type: str = "general"
    remind_at: Optional[datetime] = None

# Что нужно передать, чтобы задача обновилась
class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    due_date: Optional[date] = None
    task_type: Optional[str] = None
    status: Optional[str] = None
    remind_at: Optional[datetime] = None

# Что API возвращает в ответ
class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    due_date: Optional[date]
    task_type: str
    status: str
    remind_at: Optional[datetime]
    created_at: datetime

    #Разрешает Pydantic читать данные напрямую из объекта SQLAlchemy
    model_config = ConfigDict(from_attributes=True)