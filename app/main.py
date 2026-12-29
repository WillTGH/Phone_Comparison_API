from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database import get_db
from app.routers import phones

app = FastAPI()
app.include_router(phones.router, prefix="/api")

@app.get("/db-check")
def db_check(db: Session = Depends(get_db)):
    return {"result": db.execute(text("SELECT 1")).scalar()}