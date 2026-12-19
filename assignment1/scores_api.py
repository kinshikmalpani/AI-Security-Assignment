import json
from pathlib import Path

from fastapi import FastAPI, HTTPException


app = FastAPI()


@app.get("/students")
def get_students():
    try:
        with Path(__file__).with_name("students.json").open(encoding="utf-8") as file:
            return json.load(file)
    except (OSError, ValueError):
        raise HTTPException(status_code=500, detail="Could not read the student dataset.")
