from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import PredictionRequest, PredictionResponse, PredictionHistoryResponse
from app.security import get_current_user, get_current_user_optional
from app.ml.inference import model_predict
from app import models

router = APIRouter(prefix="", tags=["predict"])


@router.post("/predict", response_model=PredictionResponse)
def predict(
    request: PredictionRequest,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user_optional),
):
    try:
        label, confidence = model_predict(request.dict())
    except RuntimeError as exc:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(exc))

    if current_user:
        history = models.PredictionHistory(
            user_id=current_user.id,
            prediction_text="Positive" if label == "Positive" else "Negative",
            confidence=confidence,
            input_data=request.dict(),
        )
        db.add(history)
        db.commit()
        db.refresh(history)

    return {"label": label, "confidence": confidence, "details": "This is a demo result and not medical advice."}


@router.get("/history", response_model=PredictionHistoryResponse)
def get_history(current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    entries = db.query(models.PredictionHistory).filter(models.PredictionHistory.user_id == current_user.id).order_by(models.PredictionHistory.created_at.desc()).all()
    return {"history": entries}
