"""Train and serialize a K-Means pipeline for Week 4 deployment."""
from pathlib import Path
import joblib
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "HR_Cleaned_Dataset.csv"
if not DATA.exists():
    DATA = ROOT / "HR_Raw_Dataset.csv"
FEATURES = ["Age", "Years_of_Experience", "Performance_Rating", "Attendance_Percentage", "Leave_Days", "Annual_Salary_INR"]

df = pd.read_csv(DATA).drop_duplicates()
for col in FEATURES:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df.loc[~df["Attendance_Percentage"].between(0, 100), "Attendance_Percentage"] = float("nan")
df.loc[df["Age"].between(18, 100) == False, "Age"] = float("nan")
df.loc[df["Years_of_Experience"] < 0, "Years_of_Experience"] = float("nan")
df.loc[df["Performance_Rating"] < 0, "Performance_Rating"] = float("nan")
df.loc[df["Leave_Days"] < 0, "Leave_Days"] = float("nan")
df.loc[df["Annual_Salary_INR"] < 0, "Annual_Salary_INR"] = float("nan")
X = df[FEATURES]
pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
    ("kmeans", KMeans(n_clusters=2, random_state=42, n_init=10)),
])
pipeline.fit(X)
artifact_dir = ROOT / "artifacts"
artifact_dir.mkdir(exist_ok=True)
joblib.dump(pipeline, artifact_dir / "hr_clustering_pipeline.joblib")
print(f"Saved model to {artifact_dir / 'hr_clustering_pipeline.joblib'}")
print(f"Training rows: {len(X)}; features: {FEATURES}; clusters: 2")
