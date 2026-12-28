from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Phone
from app.schemas import PhoneSummary, PhoneDetailed

router = APIRouter(prefix="/phones")

@router.get("", response_model=list[PhoneSummary])
def search_phones(query: str = "", db: Session = Depends(get_db)):
    stmt = select(Phone).where(Phone.phone_name.ilike(f"%{query}%")).limit(10)
    return db.scalars(stmt).all()

@router.get("/{phone_id}", response_model=PhoneDetailed)
def get_phone(phone_id: int, db: Session = Depends(get_db)):
    phone = db.get(Phone, phone_id)
    if phone is None:
        raise HTTPException(status_code=404, detail="Phone not found")
    return phone

@router.get("/compare", response_model=list[PhoneDetailed])
def compare_phones(ids: list[int], db: Session = Depends(get_db)):
    stmt = select(Phone).where(Phone.id.in_(ids))
    return db.scalars(stmt).all()