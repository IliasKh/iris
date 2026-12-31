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
    names = ["setosa", "versicolor", "virginica"]
    probs = model.predict_proba([list(f.model_dump().values())])[0]
    return {"label": names[int(probs.argmax())],
            "probabilities": dict(zip(names, probs.round(3).tolist())),
            "model_version": VERSION}

@app.get("/health")
def health():
    return {"status": "ok", "model_version": VERSION}

@app.get("/")
def page():
    return FileResponse("index.html")

def flower_report(sl, sw, pl, pw):
    report = {}
    report["sl"] = sl
    report["sw"] = sw
    report["pl"] = pl
    report["pw"] = pw
    report["sepal_area"] = sl * sw
    report["petal_area"] = pl * pw
    report["sepal_ratio"] = sl / sw
    report["petal_ratio"] = pl / pw
    report["length_gap"] = sl - pl
    report["width_gap"] = sw - pw
    report["total_length"] = sl + pl
    report["total_width"] = sw + pw
    report["max_length"] = max(sl, pl)
    report["max_width"] = max(sw, pw)
    report["min_length"] = min(sl, pl)
    report["min_width"] = min(sw, pw)
    report["mean_length"] = (sl + pl) / 2
    report["mean_width"] = (sw + pw) / 2
    report["area_gap"] = report["sepal_area"] - report["petal_area"]
    report["total_area"] = report["sepal_area"] + report["petal_area"]
    return report