from sqlalchemy import Column, Integer, String, Text, Date, DateTime
from datetime import datetime, timezone
from database import Base

class Task(Base):
    __tablename__ = "tasks" # Имя таблицы в PostgreSQL

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False) # Название задачи
    description = Column(Text, nullable=True) # Описание задачи
    due_date = Column(Date, nullable=True) # Дата выполнения
    task_type = Column(String(50), default="general") # Тип задачи
    status = Column(String(20), default="todo") # Статусы задач
    remind_at = Column(DateTime, nullable=True) # Время напоминания для бота в tg
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
