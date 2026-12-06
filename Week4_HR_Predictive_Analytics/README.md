# Week 4 — HR Metrics & Predictive Analytics

## Employee Attrition Classification

This project explores whether recorded HR metrics can classify an employee's current recorded status as **Resigned** versus **not Resigned**.

### Dataset
Uses the repository's cleaned HR dataset: `HR_Cleaned_Dataset.csv` (downloaded from the repository's raw GitHub URL by the notebook/script).

### Target definition
- `1`: Employment_Status is `Resigned`
- `0`: Any other non-null status, including `Active` and `On Leave`

### Features
Age, gender, department, job role, location, annual salary, years of experience, performance rating, attendance percentage, and leave days. Employee ID, employee name, and the original target column are excluded from model inputs.

### Models and evaluation
- Logistic Regression
- Random Forest
- Stratified 80/20 train-test split
- Preprocessing with median/mode imputation, standard scaling, and one-hot encoding
- Five-fold stratified cross-validation on the training partition
- Accuracy, precision, recall, F1-score, ROC-AUC, confusion matrix, and ROC curve

### Run
Open `Week4_Employee_Attrition_Prediction.ipynb` in Google Colab and run all cells, or run:

```bash
pip install -r requirements.txt
python train_attrition_model.py
```

The script creates `week4_outputs/` with evaluation CSVs, model metadata, and a fitted pipeline file.

### Important limitations
The source dataset is a single HR snapshot whose target is current recorded employment status. This is a retrospective classification exercise, **not a validated prediction of future resignation**. `On Leave` is grouped with not-resigned employees. Results should be interpreted as a learning exercise, not as evidence of causation or a basis for employment decisions. A real forecasting system needs time-stamped historical data, a defined prediction horizon, leakage review, fairness assessment, external validation, and appropriate governance.
