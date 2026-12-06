"""Week 3: clustering, PCA, cross-validation and tuned classification evaluation."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.compose import ColumnTransformer
from sklearn.decomposition import PCA
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score, confusion_matrix, classification_report, accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_validate, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder

ROOT=Path(__file__).resolve().parent
OUT=ROOT/"outputs"; OUT.mkdir(exist_ok=True)
DATA=ROOT/"HR_Cleaned_Dataset.csv"
if not DATA.exists(): DATA=ROOT/"HR_Raw_Dataset.csv"
df=pd.read_csv(DATA).drop_duplicates().copy()
cluster_cols=["Age","Years_of_Experience","Performance_Rating","Attendance_Percentage","Leave_Days","Annual_Salary_INR"]
for c in cluster_cols: df[c]=pd.to_numeric(df[c],errors="coerce")
df.loc[~df["Attendance_Percentage"].between(0,100),"Attendance_Percentage"]=np.nan
Xc=Pipeline([("impute",SimpleImputer(strategy="median")),("scale",StandardScaler())]).fit_transform(df[cluster_cols])
rows=[]; labels_by={}
for k in range(2,7):
    for algo in ["K-Means","Hierarchical"]:
        model=KMeans(n_clusters=k,random_state=42,n_init=10) if algo=="K-Means" else AgglomerativeClustering(n_clusters=k,linkage="ward")
        labels=model.fit_predict(Xc); labels_by[(algo,k)]=labels
        rows.append({"Algorithm":algo,"Clusters":k,"Silhouette_Score":silhouette_score(Xc,labels),"Davies_Bouldin_Index":davies_bouldin_score(Xc,labels),"Calinski_Harabasz_Score":calinski_harabasz_score(Xc,labels)})
cl=pd.DataFrame(rows).sort_values(["Silhouette_Score","Davies_Bouldin_Index"],ascending=[False,True])
cl.to_csv(OUT/"week3_clustering_comparison.csv",index=False)
best=cl.iloc[0]; best_labels=labels_by[(best["Algorithm"],int(best["Clusters"]))]
pd.DataFrame({"Employee_ID":df["Employee_ID"],"Cluster":best_labels}).to_csv(OUT/"week3_cluster_assignments.csv",index=False)
pca=PCA(n_components=2,random_state=42); coords=pca.fit_transform(Xc)
pd.DataFrame({"Employee_ID":df["Employee_ID"],"PC1":coords[:,0],"PC2":coords[:,1],"Cluster":best_labels}).to_csv(OUT/"week3_pca_coordinates.csv",index=False)
pd.DataFrame({"Component":["PC1","PC2"],"Explained_Variance_Ratio":pca.explained_variance_ratio_}).to_csv(OUT/"week3_pca_variance.csv",index=False)

target="Employment_Status"
features=["Age","Gender","Department","Job_Role","Location","Years_of_Experience","Performance_Rating","Attendance_Percentage","Leave_Days"]
m=df.dropna(subset=[target]).copy(); X=m[features]; y=m[target].astype(str)
num=["Age","Years_of_Experience","Performance_Rating","Attendance_Percentage","Leave_Days"]
cat=["Gender","Department","Job_Role","Location"]
prep=ColumnTransformer([("num",Pipeline([("impute",SimpleImputer(strategy="median")),("scale",StandardScaler())]),num),("cat",Pipeline([("impute",SimpleImputer(strategy="most_frequent")),("onehot",OneHotEncoder(handle_unknown="ignore"))]),cat)])
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42,stratify=y)
cv=StratifiedKFold(n_splits=5,shuffle=True,random_state=42)
cv_rows=[]
for name,est in [("Decision Tree",__import__("sklearn.tree").tree.DecisionTreeClassifier(random_state=42,class_weight="balanced")),("Random Forest",RandomForestClassifier(random_state=42,class_weight="balanced",n_jobs=-1))]:
    pipe=Pipeline([("prep",prep),("model",est)])
    sc=cross_validate(pipe,Xtr,ytr,cv=cv,scoring={"accuracy":"accuracy","precision":"precision_weighted","recall":"recall_weighted","f1":"f1_weighted"},n_jobs=-1)
    cv_rows.append({"Model":name,"CV_Accuracy_Mean":sc["test_accuracy"].mean(),"CV_Accuracy_Std":sc["test_accuracy"].std(),"CV_Precision_Weighted_Mean":sc["test_precision"].mean(),"CV_Recall_Weighted_Mean":sc["test_recall"].mean(),"CV_F1_Weighted_Mean":sc["test_f1"].mean()})
pd.DataFrame(cv_rows).to_csv(OUT/"week3_cross_validation_results.csv",index=False)
pipe=Pipeline([("prep",prep),("model",RandomForestClassifier(random_state=42,class_weight="balanced",n_jobs=-1))])
grid=GridSearchCV(pipe,{"model__n_estimators":[100,200],"model__max_depth":[None,6,10],"model__min_samples_split":[2,5]},cv=cv,scoring="f1_weighted",n_jobs=-1)
grid.fit(Xtr,ytr); model=grid.best_estimator_; pred=model.predict(Xte); prob=model.predict_proba(Xte); classes=model.named_steps["model"].classes_
pd.DataFrame(confusion_matrix(yte,pred,labels=classes),index=classes,columns=classes).to_csv(OUT/"week3_confusion_matrix.csv")
metrics={"Accuracy":accuracy_score(yte,pred),"Precision_Weighted":precision_score(yte,pred,average="weighted",zero_division=0),"Recall_Weighted":recall_score(yte,pred,average="weighted",zero_division=0),"F1_Weighted":f1_score(yte,pred,average="weighted",zero_division=0)}
try: metrics["ROC_AUC_Weighted_OVR"]=roc_auc_score(yte,prob,labels=classes,multi_class="ovr",average="weighted")
except ValueError: metrics["ROC_AUC_Weighted_OVR"]=np.nan
pd.DataFrame([metrics]).to_csv(OUT/"week3_test_metrics.csv",index=False)
(OUT/"week3_classification_report.txt").write_text(classification_report(yte,pred,zero_division=0))
pd.DataFrame([{"Best_Params":str(grid.best_params_),"Best_CV_F1_Weighted":grid.best_score_}]).to_csv(OUT/"week3_best_hyperparameters.csv",index=False)
report=["# Week 3 — Unsupervised Learning & Model Evaluation","",f"- Dataset: simulated HR data; {len(df)} rows after duplicate removal.",f"- Clustering: K-Means and Ward-linkage Hierarchical clustering, k=2..6, on {', '.join(cluster_cols)}.","- Cluster metrics: silhouette (higher better), Davies-Bouldin (lower better), Calinski-Harabasz (higher better).","- PCA reduces scaled clustering features to two components.","- Classification target: Employment_Status; stratified 80/20 holdout and stratified 5-fold cross-validation.","","## Clustering comparison",cl.to_markdown(index=False,floatfmt=".4f"),"",f"Best silhouette: {best['Algorithm']} with {int(best['Clusters'])} clusters (score {best['Silhouette_Score']:.4f}).","","## PCA",f"PC1 variance: {pca.explained_variance_ratio_[0]:.4f}; PC2 variance: {pca.explained_variance_ratio_[1]:.4f}; total: {pca.explained_variance_ratio_.sum():.4f}.","","## Cross-validation",pd.DataFrame(cv_rows).to_markdown(index=False,floatfmt=".4f"),"","## Tuned classification holdout metrics",pd.DataFrame([metrics]).to_markdown(index=False,floatfmt=".4f"),"",f"Best GridSearchCV parameters: {grid.best_params_}",f"Best cross-validation weighted F1: {grid.best_score_:.4f}","","## Interpretation and limitations","Clustering is exploratory and has no ground-truth employee labels. Confusion matrix, precision, recall, F1 and ROC-AUC evaluate the supervised classifier, not the clusters.","The dataset is simulated and all results are for education only. Do not use these models for actual employment decisions."]
(OUT/"WEEK3_MODEL_EVALUATION_REPORT.md").write_text("\n".join(report)+"\n")
print(cl.to_string(index=False)); print(pd.DataFrame(cv_rows).to_string(index=False)); print(metrics); print(grid.best_params_)
\n# Week 3 reproducibility workflow: outputs are generated from the repository dataset.\n