from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import SessionLocal
from ..models import User

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/user")
def get_user(db: Session = Depends(get_db)):

    user = db.query(User).first()

    if not user:

        user = User(
            name="Schüler",
            xp=0,
            streak=0,
            level=1,
            solved_tasks=0,
            weak_topic="",
            weekly_goal=200
        )

        db.add(user)

        db.commit()

        db.refresh(user)

    return {
        "name": user.name,
        "xp": user.xp,
        "streak": user.streak,
        "level": user.level,
        "solved_tasks": user.solved_tasks,
        "weak_topic": user.weak_topic,
        "weekly_goal": user.weekly_goal
    }