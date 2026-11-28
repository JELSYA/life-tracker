import os
from dotenv import load_dotenv
from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Главная точка подключения к PostgreSQL
engine = create_engine(DATABASE_URL)

#Через сессию мы будем делать запросы к БД
SessionLocal = sessionmaker(autocommit = False, autoflush = False, bind = engine)

Base = declarative_base()

#Открытие сессия на время запроса и её закртыие 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        