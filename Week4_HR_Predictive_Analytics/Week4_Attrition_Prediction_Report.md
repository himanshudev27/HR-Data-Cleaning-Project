# Week 4 Report — HR Metrics & Predictive Analytics

## Project title
Employee Attrition Classification Using Machine Learning

## 1. Objective
The objective is to apply predictive-analytics methods to HR metrics and evaluate whether available employee attributes can classify the employee status recorded in the dataset.

## 2. Business question
Can the available HR attributes distinguish employees whose recorded employment status is Resigned from employees whose status is not Resigned?

## 3. Dataset and target
The project uses the repository's cleaned HR dataset, `HR_Cleaned_Dataset.csv`. The binary target is derived from `Employment_Status`: Resigned = 1; Active or On Leave = 0. Rows with a missing employment status are excluded. Employee identifiers, employee names, and the original target field are not used as predictors.

**Interpretation caveat:** This is retrospective classification of a recorded status, not forecasting of a future resignation event. The dataset does not define a future observation window or time-stamped predictor snapshots.

## 4. Predictors
Numeric predictors: age, annual salary, years of experience, performance rating, attendance percentage, and leave days.

Categorical predictors: gender, department, job role, and location.

## 5. Data preparation
A stratified 80/20 train-test split is used with a fixed random seed. Numeric missing values are imputed using the training median and standardized. Categorical missing values are imputed using the training mode and encoded using one-hot encoding. Preprocessing is included in scikit-learn pipelines so transformations are fitted only on training data.

## 6. Models
Two classifiers are compared:
- Logistic Regression with class weighting.
- Random Forest with class weighting and a controlled minimum leaf size.

## 7. Evaluation and validation
The held-out test set is evaluated using accuracy, precision, recall, F1-score, and ROC-AUC. A confusion matrix and ROC curve are generated for the model with the highest test ROC-AUC. Five-fold stratified cross-validation is performed on the training partition. The notebook exports model evaluation and cross-validation tables.

## 8. Results
Run all cells in the notebook to populate this section with the measured model metrics and generated visualisations. No numerical performance claims are pre-filled because the model has not yet been executed and validated in the target runtime.

## 9. Limitations and responsible use
The dataset represents a single snapshot and the target describes current status. Consequently, high test metrics would indicate association with the recorded labels, not reliable prediction of future employee turnover. On Leave is grouped with not-resigned employees for this binary task. The dataset may be simulated and may not represent real organisational behaviour. Predictions must not be used for hiring, firing, promotion, compensation, or other consequential employment decisions. A genuine attrition forecasting project requires time-indexed historical data, a defined prediction horizon, careful leakage checks, subgroup/fairness analysis, external validation, and HR/legal governance.

## 10. Deliverables
- Executable Jupyter notebook
- Reproducible Python training script
- Requirements file
- Model and evaluation outputs generated after execution

## 11. Conclusion
The task demonstrates an end-to-end machine-learning workflow for an HR classification problem: data validation, preprocessing, model training, comparison, cross-validation, and evaluation. The final conclusions should be written only after inspecting the actual notebook outputs.
