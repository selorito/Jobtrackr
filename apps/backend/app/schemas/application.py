from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ApplicationCreate(BaseModel):
    company: str
    position: str
    status: str = "applied"
    notes: Optional[str] = None
    job_description: Optional[str] = None

class ApplicationResponse(BaseModel):
    id: int
    company: str
    position: str
    status: str
    applied_date: datetime
    notes: Optional[str] = None

class ApplicationUpdate(BaseModel):
    company: Optional[str] = None
    position: Optional[str] = None
    status: Optional[str] = None
    notes: Optional[str] = None

    class Config:
        from_attributes = True