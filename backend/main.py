from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from database import SessionLocal

app = FastAPI()

# Allow Vite frontend
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/counter")
def get_counter():
    db = SessionLocal()
    result = db.execute(text("SELECT value FROM counter WHERE id=1"))
    value = result.scalar()
    db.close()
    return {"value": value}

@app.post("/counter/increment")
def increment_counter():
    db = SessionLocal()
    db.execute(text("UPDATE counter SET value = value + 1 WHERE id=1"))
    db.commit()

    result = db.execute(text("SELECT value FROM counter WHERE id=1"))
    value = result.scalar()
    db.close()

    return {"value": value}
