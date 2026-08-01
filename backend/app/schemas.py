from datetime import datetime
from typing import Any, List, Optional
from pydantic import BaseModel, EmailStr, Field


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    email: Optional[str] = None


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


class UserRead(BaseModel):
    id: int
    email: EmailStr

    class Config:
        orm_mode = True


class PredictionRequest(BaseModel):
    age: int = Field(..., ge=18, le=120)
    sex: int = Field(..., ge=0, le=1)
    chest_pain_type: int = Field(..., ge=0, le=3)
    resting_bp: int = Field(..., ge=80, le=240)
    cholesterol: int = Field(..., ge=100, le=600)
    fasting_bs: int = Field(..., ge=0, le=1)
    rest_ecg: int = Field(..., ge=0, le=2)
    max_hr: int = Field(..., ge=60, le=220)
    exercise_angina: int = Field(..., ge=0, le=1)
    st_depression: float = Field(..., ge=0.0, le=10.0)
    st_slope: int = Field(..., ge=0, le=2)
    num_vessels: int = Field(..., ge=0, le=3)
    thal: int = Field(..., ge=0, le=2)


class PredictionResponse(BaseModel):
    label: str
    confidence: float
    details: Optional[str] = None


class PredictionHistoryItem(BaseModel):
    id: int
    prediction_text: str
    confidence: float
    input_data: Any
    created_at: datetime

    class Config:
        orm_mode = True


class PredictionHistoryResponse(BaseModel):
    history: List[PredictionHistoryItem]
