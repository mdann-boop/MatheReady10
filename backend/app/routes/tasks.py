from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import random

from ..database import SessionLocal
from ..models import Task, User

router = APIRouter()

used_task_ids = []


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/task")
def get_task(db: Session = Depends(get_db)):

    global used_task_ids

    tasks = db.query(Task).all()

    user = db.query(User).first()

    available_tasks = [
        task for task in tasks
        if task.id not in used_task_ids
    ]

    # Wenn alle Aufgaben benutzt wurden
    if len(available_tasks) == 0:
        used_task_ids = []
        available_tasks = tasks

    # Adaptive KI:
    # Schwache Themen häufiger anzeigen
    if user and user.weak_topic:

        weak_tasks = [
            task for task in available_tasks
            if task.topic == user.weak_topic
        ]

        if weak_tasks and random.random() < 0.6:
            task = random.choice(weak_tasks)
        else:
            task = random.choice(available_tasks)

    else:
        task = random.choice(available_tasks)

    used_task_ids.append(task.id)

    return {
        "id": task.id,
        "topic": task.topic,
        "question": task.question,
        "hint": task.hint
    }


@router.post("/check")
def check(data: dict, db: Session = Depends(get_db)):

    task = db.query(Task).filter(Task.id == data["task_id"]).first()

    if not task:
        return {
            "correct": False,
            "hint": "Aufgabe nicht gefunden"
        }

    # Antworten bereinigen
    user_answer = str(data["user_answer"]).strip().lower()
    correct_answer = str(task.answer).strip().lower()

    user_answer = user_answer.replace(",", ".")
    correct_answer = correct_answer.replace(",", ".")

    # Flexible Prüfung
    is_correct = user_answer == correct_answer

    user = db.query(User).first()

    if user:

        if is_correct:

            user.xp += 10

            user.streak += 1

            user.solved_tasks += 1

            user.level = (user.xp // 50) + 1

        else:

            user.streak = 0

            # Schwaches Thema speichern
            user.weak_topic = task.topic

        db.commit()

    return {
        "correct": is_correct,
        "hint": task.hint
    }