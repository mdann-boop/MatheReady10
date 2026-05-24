from sqlalchemy import Column, Integer, String

from .database import Base


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True)

    topic = Column(String)

    question = Column(String)

    answer = Column(String)

    hint = Column(String)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)

    name = Column(String)

    xp = Column(Integer, default=0)

    streak = Column(Integer, default=0)

    level = Column(Integer, default=1)

    solved_tasks = Column(Integer, default=0)

    weak_topic = Column(String, default="")

    weekly_goal = Column(Integer, default=200)