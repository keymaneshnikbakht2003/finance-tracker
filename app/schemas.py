from pydantic import BaseModel, Field
from datetime import datetime
from app.models import TransactionType
from typing import Optional

class TransactionCreate(BaseModel):
    title: str
    amount: float = Field(gt=0, description="Must be greater than 0")
    type: TransactionType
    category: str
    note: Optional[str] = None

class TransactionResponse(TransactionCreate):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True