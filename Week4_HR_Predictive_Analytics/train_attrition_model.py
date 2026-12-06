"""Week 4 HR attrition classification pipeline. Run: python train_attrition_model.py"""
import os, json
import pandas as pd
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
import joblib

DATA_URL = "https://raw.githubusercontent.com/himanshudev27/HR-Data-Cleaning-Project/main/HR_Cleaned_Dataset.csv"
RANDOM_STATE = 42
df = pd.read_csv(DATA_URL)
numeric = ['Age','Annual_Salary_INR','Years_of_Experience','Performance_Rating','Attendance_Percentage','Leave_Days']
categorical = ['Gender','Department','Job_Role','Location']
required = numeric + categorical + ['Employment_Status']
missing = sorted(set(required)-set(df.columns))
if missing: raise ValueError(f"Missing required columns: {missing}")
df = df.dropna(subset=['Employment_Status']).copy()
y = (df['Employment_Status'].astype(str).str.strip().str.lower() == 'resigned').astype(int)
X = df[numeric+categorical]
X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=.2,random_state=RANDOM_STATE,stratify=y)
prep = ColumnTransformer([
 ('num',Pipeline([('imputer',SimpleImputer(strategy='median')),('scale',StandardScaler())]),numeric),
 ('cat',Pipeline([('imputer',SimpleImputer(strategy='most_frequent')),('onehot',OneHotEncoder(handle_unknown='ignore'))]),categorical)
])
models = {
 'Logistic Regression': LogisticRegression(max_iter=2000,class_weight='balanced',random_state=RANDOM_STATE),
 'Random Forest': RandomForestClassifier(n_estimators=300,class_weight='balanced',random_state=RANDOM_STATE,min_samples_leaf=2)
}
os.makedirs('week4_outputs',exist_ok=True)
rows=[]; fitted={}
for name, estimator in models.items():
 pipe=Pipeline([('preprocess',prep),('model',estimator)])
 pipe.fit(X_train,y_train); fitted[name]=pipe
 pred=pipe.predict(X_test); prob=pipe.predict_proba(X_test)[:,1]
 rows.append({'Model':name,'Accuracy':accuracy_score(y_test,pred),'Precision':precision_score(y_test,pred,zero_division=0),'Recall':recall_score(y_test,pred,zero_division=0),'F1':f1_score(y_test,pred,zero_division=0),'ROC_AUC':roc_auc_score(y_test,prob)})
results=pd.DataFrame(rows).sort_values('ROC_AUC',ascending=False)
results.to_csv('week4_outputs/model_evaluation_results.csv',index=False)
cv=StratifiedKFold(n_splits=5,shuffle=True,random_state=RANDOM_STATE)
cv_rows=[]
for name,pipe in fitted.items():
 scores=cross_val_score(pipe,X_train,y_train,cv=cv,scoring='roc_auc')
 cv_rows.append({'Model':name,'CV ROC-AUC mean':scores.mean(),'CV ROC-AUC std':scores.std()})
pd.DataFrame(cv_rows).to_csv('week4_outputs/cross_validation_results.csv',index=False)
best=results.iloc[0]['Model']; joblib.dump(fitted[best],'week4_outputs/attrition_classification_pipeline.joblib')
with open('week4_outputs/model_metadata.json','w') as f:
 json.dump({'selected_model':best,'target':'1=Resigned, 0=not resigned','test_size':.2,'random_state':RANDOM_STATE,'limitation':'Retrospective status classification, not future attrition forecasting.'},f,indent=2)
print(results.to_string(index=False)); print('Saved artifacts to week4_outputs/')
