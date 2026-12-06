# Week 3 Submission Guide

The executed report is generated at [outputs/WEEK3_MODEL_EVALUATION_REPORT.md](outputs/WEEK3_MODEL_EVALUATION_REPORT.md) after the GitHub Actions workflow completes.

## Unsupervised learning
- K-Means and Hierarchical (Agglomerative, Ward linkage) clustering, testing k=2 through 6.
- Cluster evaluation using silhouette score, Davies-Bouldin index and Calinski-Harabasz score.
- PCA reduces the standardized numeric feature space to two components.

## Supervised model evaluation
- Stratified 5-fold cross-validation for Decision Tree and Random Forest.
- GridSearchCV tunes Random Forest parameters.
- Stratified 80/20 holdout evaluation includes confusion matrix, accuracy, weighted precision, weighted recall, weighted F1 and weighted one-vs-rest ROC-AUC.

## Run locally
```bash
pip install -r requirements.txt tabulate
python train_week3_models.py
```

## Responsible use
The HR dataset is simulated. Clusters are exploratory, and classification outputs are educational only. Do not use these models for real employment decisions.
