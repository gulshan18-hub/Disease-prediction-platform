from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine
from app.models import Base
from app.routers import auth, health, predict
from app.ml.inference import load_artifacts

app = FastAPI(
    title="Disease Prediction Platform",
    description="FastAPI backend for a disease prediction demo with auth, prediction, and history storage.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

@app.on_event("startup")
def startup_event():
    try:
        load_artifacts()
    except RuntimeError:
        # Model artifact may not exist yet, allow startup to continue for training and tests.
        pass

app.include_router(health.router)
app.include_router(auth.router)
app.include_router(predict.router)
