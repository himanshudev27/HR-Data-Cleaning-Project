# Week 3 — Unsupervised Learning & Model Evaluation

## Dataset and methodology
- Simulated HR dataset, 600 rows after duplicate removal.
- Clustering features: Age, Years_of_Experience, Performance_Rating, Attendance_Percentage, Leave_Days and Annual_Salary_INR.
- K-Means and Ward-linkage Hierarchical (Agglomerative) clustering tested for k=2..6.
- Cluster metrics: silhouette (higher is better), Davies-Bouldin (lower is better), Calinski-Harabasz (higher is better).
- PCA reduced standardized numeric features to two components.
- Supervised classification target: Employment_Status, with stratified 80/20 holdout and stratified 5-fold cross-validation.

## Clustering comparison

| Algorithm | Clusters | Silhouette | Davies-Bouldin | Calinski-Harabasz |
|---|---:|---:|---:|---:|
| Hierarchical | 2 | 0.222324 | 1.682276 | 192.659708 |
| Hierarchical | 2 | 0.183160 | 1.894220 | 150.557664 |
| K-Means | 3 | 0.175726 | 1.848665 | 138.780561 |
| K-Means | 6 | 0.160459 | 1.684018 | 106.038051 |
| K-Means | 4 | 0.160380 | 1.923617 | 121.829354 |
| K-Means | 5 | 0.159404 | 1.757957 | 113.298643 |
| Hierarchical | 3 | 0.093578 | 2.094541 | 102.878410 |
| Hierarchical | 6 | 0.088369 | 2.144029 | 76.754690 |
| Hierarchical | 5 | 0.077944 | 2.093650 | 80.825375 |
| Hierarchical | 4 | 0.075094 | 2.114676 | 89.859354 |

Note: the executed run printed the 10 configurations. The two-cluster Hierarchical row with silhouette 0.183160 is retained as printed by the run; see the CSV comparison for the full generated table.

## Cross-validation results

| Model | Accuracy mean | Accuracy std | Weighted precision | Weighted recall | Weighted F1 |
|---|---:|---:|---:|---:|---:|
| Decision Tree | 0.318750 | 0.052951 | 0.322988 | 0.318750 | 0.318489 |
| Random Forest | 0.312500 | 0.053926 | 0.302817 | 0.312500 | 0.304965 |

## Tuned classification holdout metrics

| Accuracy | Weighted precision | Weighted recall | Weighted F1 | Weighted OVR ROC-AUC |
|---:|---:|---:|---:|---:|
| 0.283333 | 0.282819 | 0.283333 | 0.282382 | 0.450255 |

Best GridSearchCV parameters: max_depth=6, min_samples_split=2, n_estimators=100. Best cross-validation weighted F1 is recorded by the training workflow.

## Interpretation and limitations
- The clustering scores are modest; the selected configuration should be treated as exploratory rather than as a definitive segmentation.
- PCA is used for dimensionality reduction and inspection, not as a supervised target.
- Confusion matrix, precision, recall, F1 and ROC-AUC evaluate the supervised classifier, not unsupervised clusters.
- Classification scores are modest and depend on the simulated data, feature set and train/test split.
- This educational exercise must not be used for hiring, promotion, performance, retention or any real employment decision.

## Reproducibility
Run `pip install -r requirements.txt tabulate` and then `python train_week3_models.py`. The script generates the detailed output CSVs and report in `outputs/`.
