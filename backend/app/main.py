from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import Base, engine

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


@app.get("/")
def root():
    return {
        "status": "Mathe Ready 10 V9 läuft 🚀"
    }