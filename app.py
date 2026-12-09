"""FastAPI service for educational, exploratory HR-data clustering only."""
from pathlib import Path
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "artifacts" / "hr_clustering_pipeline.joblib"
FEATURES = ["Age", "Years_of_Experience", "Performance_Rating", "Attendance_Percentage", "Leave_Days", "Annual_Salary_INR"]

app = FastAPI(title="HR Analytics Clustering API", version="1.0.0",
              description="Educational demonstration using simulated data. Cluster labels are exploratory and must not be used for employment decisions.")

class EmployeeFeatures(BaseModel):
    age: float = Field(..., ge=18, le=100)
    years_of_experience: float = Field(..., ge=0, le=60)
    performance_rating: float = Field(..., ge=0, le=10)
    attendance_percentage: float = Field(..., ge=0, le=100)
    leave_days: float = Field(..., ge=0, le=365)
    annual_salary_inr: float = Field(..., ge=0)

def load_pipeline():
    if not MODEL_PATH.exists():
        raise HTTPException(status_code=503, detail="Model artifact not found. Run python train_week4_model.py first.")
    return joblib.load(MODEL_PATH)

@app.get("/")
def home():
    return {"message": "HR Analytics Clustering API", "docs": "/docs", "health": "/health",
            "notice": "Educational use only; cluster assignments are not employee assessments."}

@app.get("/health")
def health():
    return {"status": "ok", "model_available": MODEL_PATH.exists()}

@app.post("/predict")
def predict(payload: EmployeeFeatures):
    pipeline = load_pipeline()
    row = pd.DataFrame([{
        "Age": payload.age,
        "Years_of_Experience": payload.years_of_experience,
        "Performance_Rating": payload.performance_rating,
        "Attendance_Percentage": payload.attendance_percentage,
        "Leave_Days": payload.leave_days,
        "Annual_Salary_INR": payload.annual_salary_inr,
    }], columns=FEATURES)
    try:
        cluster = int(pipeline.predict(row)[0])
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Prediction failed: {exc}") from exc
    return {"cluster_id": cluster, "interpretation": "Exploratory similarity group only; not a measure of employee quality or suitability.",
            "disclaimer": "Simulated-data educational demo. Do not use for hiring, firing, promotion, pay, or other employment decisions."}
