from contextlib import asynccontextmanager
from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI

from app.schemas import HeartInput, PredictionOut

MODEL_PATH = Path(__file__).resolve().parent.parent / "model" / "heart_model.joblib"
FEATURES = list(HeartInput.model_fields)
state = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    state["model"] = joblib.load(MODEL_PATH)
    yield


app = FastAPI(title="Heart Disease Prediction API", lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/info")
def info():
    return {"model_type": type(state["model"]).__name__, "features": FEATURES}


@app.post("/predict", response_model=PredictionOut)
def predict(data: HeartInput):
    X = pd.DataFrame([data.model_dump()], columns=FEATURES)
    prob = float(state["model"].predict_proba(X)[0][1])
    return PredictionOut(heart_disease=prob >= 0.5, probability=round(prob, 4))
