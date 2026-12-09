# HR Data Collection, Cleaning and Validation

## Project Overview
This project demonstrates the process of collecting, cleaning, validating, and preparing HR employee data for further analysis.

A simulated HR dataset containing 600 employee records was created with realistic data-quality issues, including missing values, duplicate records, inconsistent formats, incorrect data types, and invalid entries.

## Objectives
- Import and inspect HR datasets.
- Identify and handle missing values.
- Remove duplicate records.
- Correct data types.
- Standardize categorical variables.
- Validate employee records.
- Export a cleaned dataset.

## Tools & Technologies
- Python
- Pandas
- NumPy
- Jupyter Notebook
- Microsoft Excel

## Dataset Features
- Employee ID
- Employee Name
- Age and Gender
- Department and Job Role
- Location
- Date of Joining
- Annual Salary
- Years of Experience
- Performance Rating
- Attendance Percentage
- Leave Days
- Employment Status

## Data Cleaning Process
1. Dataset import and inspection.
2. Missing value identification.
3. Duplicate removal.
4. Data type conversion.
5. Invalid value detection and correction.
6. Standardization of categorical values.
7. Missing value imputation.
8. Data validation.
9. Export of cleaned dataset.

## Project Files
| File | Description |
|---|---|
| HR_Raw_Dataset.csv | Original simulated dataset |
| HR_Cleaned_Dataset.csv | Cleaned dataset |
| HR_Data_Cleaning.ipynb | Python cleaning notebook |
| HR_Data_Cleaning_Report.pdf | Project methodology and findings |
| HR_Validation_Summary.csv | Statistical summary |

## Key Learning Outcomes
- Practical data preprocessing using Pandas.
- Handling real-world data-quality challenges.
- Data validation and consistency checks.
- Reproducible data cleaning workflows.

## Dataset Disclaimer
This project uses simulated employee data for educational purposes. It does not contain actual employee records.

## Author
Himanshu Raj


## Week 1 – Python for Machine Learning & Data Preprocessing

An additional notebook extends this project with machine-learning preprocessing using the existing simulated HR dataset.

### Additional workflow
- Data inspection using Pandas and NumPy
- Duplicate removal, type conversion and missing-value imputation
- Feature selection and target separation
- One-Hot Encoding of categorical features
- StandardScaler normalization of numerical features
- Exploratory Data Analysis with Matplotlib and Seaborn
- Train/test splitting and preprocessing pipelines to avoid data leakage
- Export of cleaned, training and testing datasets

### New files
| File | Description |
|---|---|
| `Week1_HR_Data_Preprocessing.ipynb` | Week 1 preprocessing notebook |
| `requirements.txt` | Python dependencies |
| `outputs/` | Generated cleaned and preprocessed CSV files (created when notebook runs) |

Run `pip install -r requirements.txt`, then open the Week 1 notebook in Jupyter. Keep `HR_Raw_Dataset.csv` in the repository root.

**Responsible-use note:** The dataset is simulated. Employment status is used only as an educational example target and must not be used for real employment decisions.

## Week 2 – Supervised Machine Learning

Week 2 trains and evaluates supervised models for regression and classification using the simulated HR dataset. The training workflow runs through GitHub Actions and commits the generated comparison tables and confusion matrix.

### Models evaluated
- Regression: Linear Regression, Decision Tree, Random Forest and K-Nearest Neighbors (KNN)
- Classification: Logistic Regression, Decision Tree, Random Forest and KNN

### Results and submission
- [Week 2 internship submission report](WEEK2_INTERNSHIP_SUBMISSION.md)
- [Executed training results](outputs/WEEK2_TRAINING_RESULTS.md)
- [Regression metrics](outputs/week2_regression_model_comparison.csv)
- [Classification metrics](outputs/week2_classification_model_comparison.csv)
- [Confusion matrix](outputs/week2_confusion_matrix.csv)
- [Training script](train_week2_models.py)
- [Supervised ML notebook](Week2_Supervised_ML_Models.ipynb)

**Responsible-use note:** All HR data is simulated and intended for learning only. Model outputs must not be used for real employment decisions.


## Week 3 – Unsupervised Learning & Model Evaluation

Week 3 adds clustering, dimensionality reduction and model evaluation using the simulated HR dataset.

### Methods
- K-Means and Hierarchical (Agglomerative, Ward linkage) clustering for k=2 through 6.
- Cluster comparison using silhouette score, Davies-Bouldin index and Calinski-Harabasz score.
- Principal Component Analysis (PCA) to reduce scaled numeric features to two components.
- Stratified 5-fold cross-validation for Decision Tree and Random Forest classifiers.
- Random Forest hyperparameter tuning with GridSearchCV.
- Holdout evaluation with confusion matrix, accuracy, weighted precision, weighted recall, weighted F1 and weighted one-vs-rest ROC-AUC.

### Week 3 files
| File | Description |
|---|---|
| `Week3_Unsupervised_Learning_Model_Evaluation.ipynb` | Notebook to run the Week 3 workflow |
| `train_week3_models.py` | Reproducible clustering and evaluation script |
| `.github/workflows/week3-train.yml` | Automated GitHub Actions workflow |
| `WEEK3_SUBMISSION_GUIDE.md` | Task and submission guide |
| `outputs/WEEK3_MODEL_EVALUATION_REPORT.md` | Executed report generated by the workflow |
| `outputs/week3_*.csv` | Clustering, PCA, cross-validation, hyperparameter and test metrics |

Run locally with `pip install -r requirements.txt tabulate` followed by `python train_week3_models.py`.

**Responsible-use note:** The dataset is simulated. Clusters are exploratory and classifier metrics are educational only; do not use the outputs for actual employment decisions.


## Week 4 – AI Project Deployment & Capstone

Week 4 packages the simulated HR clustering workflow as a FastAPI service. A scikit-learn preprocessing and K-Means pipeline is serialized with Joblib and loaded by the API for exploratory cluster assignment.

### Week 4 files
| File | Description |
|---|---|
| `train_week4_model.py` | Preprocessing, K-Means training and Joblib serialization |
| `app.py` | FastAPI service with health and prediction endpoints |
| `render.yaml` | Render deployment configuration |
| `WEEK4_DEPLOYMENT_GUIDE.md` | Local setup, API testing and deployment steps |
| `WEEK4_PRESENTATION_OUTLINE.md` | Capstone presentation content |

Run `pip install -r requirements.txt`, then `python train_week4_model.py`, then `uvicorn app:app --reload`. Open `http://127.0.0.1:8000/docs` to test the API. Render deployment is configured through `render.yaml`; a live URL requires deployment from the repository owner's Render account.

**Responsible-use note:** This uses simulated data. Cluster labels are exploratory groupings only and must not be used for hiring, firing, promotion, compensation, or other employment decisions.
