from fastapi import FastAPI
from sqlalchemy import text

from database import engine

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Backend ажиллаж байна"}

@app.get("/db")
def test_db():

    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT 'PostgreSQL connected!'")
        )

        message = result.fetchone()[0]

    return {"database": message}