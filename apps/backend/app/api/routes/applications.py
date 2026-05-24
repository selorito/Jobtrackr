from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.application import Application
from app.schemas.application import ApplicationCreate, ApplicationResponse,ApplicationUpdate
from typing import List
from app.core.security import get_current_user
from app.models.user import User

router = APIRouter()

@router.post("/", response_model=ApplicationResponse)
def create_application(data: ApplicationCreate, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    application = Application(**data.model_dump())
    db.add(application)
    db.commit()
    db.refresh(application)
    return application

@router.get("/", response_model=List[ApplicationResponse])
def get_applications(db: Session = Depends(get_db),current_user:User = Depends(get_current_user)):
    return db.query(Application).all()
@router.get("/{id}", response_model=ApplicationResponse)
def get_application(id: int, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    application = db.query(Application).filter(Application.id == id).first()
    if application is None:
        raise HTTPException(status_code=404, detail="Başvuru bulunamadı")
    return application

@router.delete("/{id}")
def delete_application(id: int, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    application = db.query(Application).filter(Application.id == id).first()
    if application is None:
        raise HTTPException(status_code=404, detail="Başvuru bulunamadı")
    db.delete(application)
    db.commit()
    return {"message": "Başvuru silindi"}

@router.put("/{id}", response_model=ApplicationResponse)
def update_application(id: int, data: ApplicationUpdate, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    application = db.query(Application).filter(Application.id == id).first()
    
    if application is None:
        raise HTTPException(status_code=404, detail="Başvuru bulunamadı")
    
    update_data = data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(application, key, value)
    
    db.commit()
    db.refresh(application)
    return application