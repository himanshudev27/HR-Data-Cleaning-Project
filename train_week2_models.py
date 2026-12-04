import os
from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.tree import DecisionTreeRegressor, DecisionTreeClassifier
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.neighbors import KNeighborsRegressor, KNeighborsClassifier
from sklearn.metrics import (mean_absolute_error, mean_squared_error, r2_score,
    accuracy_score, precision_score, recall_score, f1_score, classification_report,
    confusion_matrix)

DATA_URL = "https://raw.githubusercontent.com/himanshudev27/HR-Data-Cleaning-Project/main/HR_Raw_Dataset.csv"
df = pd.read_csv("HR_Raw_Dataset.csv" if Path("HR_Raw_Dataset.csv").exists() else DATA_URL)
raw_rows = len(df)
df = df.drop_duplicates().copy()

for c in ["Gender","Department","Job_Role","Location","Employment_Status"]:
    df[c] = df[c].astype("string").str.strip()
for c in ["Department","Job_Role","Location","Gender","Employment_Status"]:
    df[c] = df[c].str.title()
# Convert pandas nullable string values to ordinary object/np.nan for sklearn imputers.
for c in ["Gender","Department","Job_Role","Location","Employment_Status"]:
    df[c] = df[c].astype(object).where(df[c].notna(), np.nan)
for c in ["Age","Annual_Salary_INR","Years_of_Experience","Performance_Rating","Attendance_Percentage","Leave_Days"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")
df.loc[~df["Attendance_Percentage"].between(0,100), "Attendance_Percentage"] = np.nan
df.loc[df["Leave_Days"] < 0, "Leave_Days"] = np.nan
df.loc[df["Age"] <= 0, "Age"] = np.nan
df.loc[df["Annual_Salary_INR"] <= 0, "Annual_Salary_INR"] = np.nan

features = ["Age","Gender","Department","Job_Role","Location","Years_of_Experience","Performance_Rating","Attendance_Percentage","Leave_Days"]
num = ["Age","Years_of_Experience","Performance_Rating","Attendance_Percentage","Leave_Days"]
cat = ["Gender","Department","Job_Role","Location"]
pre = ColumnTransformer([
 ("num", Pipeline([("imputer",SimpleImputer(strategy="median")),("scale",StandardScaler())]), num),
 ("cat", Pipeline([("imputer",SimpleImputer(strategy="most_frequent")),("onehot",OneHotEncoder(handle_unknown="ignore"))]), cat)
])
os.makedirs("outputs",exist_ok=True)

# Regression: predict observed annual salary; target is excluded from features.
reg = df.dropna(subset=["Annual_Salary_INR"])
Xtr,Xte,ytr,yte = train_test_split(reg[features],reg["Annual_Salary_INR"],test_size=.2,random_state=42)
reg_models = {
 "Linear Regression":LinearRegression(),
 "Decision Tree":DecisionTreeRegressor(max_depth=6,random_state=42),
 "Random Forest":RandomForestRegressor(n_estimators=200,max_depth=10,random_state=42,n_jobs=-1),
 "K-Nearest Neighbors":KNeighborsRegressor(n_neighbors=5)
}
reg_rows=[]
for name,model in reg_models.items():
 pipe=Pipeline([("prep",pre),("model",model)])
 pipe.fit(Xtr,ytr)
 pred=pipe.predict(Xte)
 reg_rows.append({"Model":name,"MAE_INR":mean_absolute_error(yte,pred),"RMSE_INR":mean_squared_error(yte,pred)**.5,"R2":r2_score(yte,pred)})
reg_results=pd.DataFrame(reg_rows).sort_values("RMSE_INR")
reg_results.to_csv("outputs/week2_regression_model_comparison.csv",index=False)

# Classification: predict employment status.
clf=df.dropna(subset=["Employment_Status"])
Xtr,Xte,ytr,yte=train_test_split(clf[features],clf["Employment_Status"].astype(str),test_size=.2,random_state=42,stratify=clf["Employment_Status"].astype(str))
clf_models={
 "Logistic Regression":LogisticRegression(max_iter=2000,class_weight="balanced"),
 "Decision Tree":DecisionTreeClassifier(max_depth=6,class_weight="balanced",random_state=42),
 "Random Forest":RandomForestClassifier(n_estimators=200,max_depth=10,class_weight="balanced",random_state=42,n_jobs=-1),
 "K-Nearest Neighbors":KNeighborsClassifier(n_neighbors=5)
}
clf_rows=[]
for name,model in clf_models.items():
 pipe=Pipeline([("prep",pre),("model",model)])
 pipe.fit(Xtr,ytr)
 pred=pipe.predict(Xte)
 clf_rows.append({"Model":name,"Accuracy":accuracy_score(yte,pred),"Precision_weighted":precision_score(yte,pred,average="weighted",zero_division=0),"Recall_weighted":recall_score(yte,pred,average="weighted",zero_division=0),"F1_weighted":f1_score(yte,pred,average="weighted",zero_division=0)})
clf_results=pd.DataFrame(clf_rows).sort_values("F1_weighted",ascending=False)
clf_results.to_csv("outputs/week2_classification_model_comparison.csv",index=False)
best=clf_results.iloc[0]["Model"]
best_model=Pipeline([("prep",pre),("model",clf_models[best])]).fit(Xtr,ytr)
pred=best_model.predict(Xte)
pd.DataFrame(confusion_matrix(yte,pred),index=best_model.named_steps["model"].classes_,columns=best_model.named_steps["model"].classes_).to_csv("outputs/week2_confusion_matrix.csv")
with open("outputs/WEEK2_TRAINING_RESULTS.md","w") as f:
 f.write("# Week 2 — Supervised ML: executed results\\n\\n")
 f.write(f"- Source dataset rows: {raw_rows}; rows after duplicate removal: {len(df)}\\n")
 f.write(f"- Regression training/test rows: {len(Xtr) if False else int(len(reg)*.8)}/{len(reg)-int(len(reg)*.8)}\\n")
 f.write("- Regression metrics: MAE and RMSE (INR; lower is better), R² (higher is better).\\n\\n## Regression comparison\\n\\n")
 f.write(reg_results.to_markdown(index=False,floatfmt=".4f"))
 f.write("\\n\\n## Classification comparison\\n\\n")
 f.write(clf_results.to_markdown(index=False,floatfmt=".4f"))
 f.write(f"\\n\\nBest regression by RMSE: **{reg_results.iloc[0]['Model']}**.\\n")
 f.write(f"Best classification by weighted F1: **{best}**.\\n")
 f.write("\\nDataset is simulated; educational use only, not for employment decisions.\\n")
print("REGRESSION RESULTS\\n",reg_results.to_string(index=False))
print("\\nCLASSIFICATION RESULTS\\n",clf_results.to_string(index=False))
