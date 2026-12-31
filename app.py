import os
from pathlib import Path
import joblib
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from train import train

VERSION = os.getenv("MODEL_VERSION", "1.0.0")
if not Path("model.joblib").exists():
    train()
model = joblib.load("model.joblib")
app = FastAPI()

class Flower(BaseModel):
    sepal_length: float = Field(gt=0, le=10)
    sepal_width: float = Field(gt=0, le=10)
    petal_length: float = Field(gt=0, le=10)
    petal_width: float = Field(gt=0, le=10)

@app.post("/predict")
def predict(f: Flower):
    label = int(model.predict([list(f.model_dump().values())])[0])
    return {"label": ["setosa", "versicolor", "virginica"][label], "model_version": VERSION}

@app.get("/health")
def health():
    return {"status": "ok", "model_version": VERSION}

@app.get("/")
def page():
    return FileResponse("index.html")
