from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import Base, engine, SessionLocal
from .models import Task, User

from .routes import tasks
from .routes import users

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tasks.router)
app.include_router(users.router)


# 🚀 Automatische Seed-Daten
db = SessionLocal()

if db.query(Task).count() == 0:

    sample_tasks = [

        Task(
            topic="Pythagoras",
            question="Ein Rechteck ist 6 cm breit und 8 cm lang. Berechne die Diagonale.",
            answer="10 cm",
            hint="Die Diagonale bildet die Hypotenuse."
        ),

        Task(
            topic="Prozentrechnung",
            question="Ein Fahrrad kostet 800 €. Es gibt 15% Rabatt. Wie viel kostet das Fahrrad danach?",
            answer="680 €",
            hint="Berechne zuerst den Rabatt."
        ),

        Task(
            topic="Lineare Funktionen",
            question="Bestimme die Steigung der Funktion y = -3x + 7.",
            answer="-3",
            hint="Die Steigung steht vor dem x."
        ),

    ]

    db.add_all(sample_tasks)
    db.commit()


@app.get("/")
def root():
    return {
        "status": "Mathe Ready 10 V9 läuft 🚀"
    }