# Week 2 Internship Submission — Supervised Machine Learning

**Project:** HR Data Collection, Cleaning and Validation  
**Author:** Himanshu Raj  
**Repository:** https://github.com/himanshudev27/HR-Data-Cleaning-Project

## Objective

The objective of Week 2 was to implement and evaluate supervised machine-learning algorithms on the prepared HR dataset. The work covers both regression and classification so that different model types and evaluation metrics can be compared.

## Work completed

The training workflow loaded the simulated HR dataset, removed duplicate records, prepared numerical and categorical features, handled missing values, and built preprocessing pipelines for model training. A train/test split was used to evaluate models on held-out data.

The regression task predicts annual salary and compares Linear Regression, Decision Tree, Random Forest, and K-Nearest Neighbors (KNN). Performance was measured using Mean Absolute Error (MAE), Root Mean Squared Error (RMSE), and the coefficient of determination (R²). Lower MAE and RMSE indicate smaller prediction errors, while a higher R² indicates that the model explains more variance in the target.

The classification task predicts the employment-status category and compares Logistic Regression, Decision Tree, Random Forest, and KNN. Models were evaluated using accuracy, weighted precision, weighted recall, and weighted F1-score. A confusion matrix was also generated to inspect class-level predictions.

## Dataset and execution

- Source dataset rows: 612
- Rows after duplicate removal: 600
- Regression training/test split: 462 / 116
- Execution: GitHub Actions workflow, completed successfully
- Training script: [train_week2_models.py](train_week2_models.py)
- Notebook: [Week2_Supervised_ML_Models.ipynb](Week2_Supervised_ML_Models.ipynb)

## Results

### Regression comparison

| Model | MAE (INR) | RMSE (INR) | R² |
|---|---:|---:|---:|
| Linear Regression | 10,739.83 | 13,719.02 | 0.4517 |
| Random Forest | 11,201.61 | 14,336.47 | 0.4013 |
| K-Nearest Neighbors | 12,170.52 | 15,207.21 | 0.3264 |
| Decision Tree | 11,797.74 | 16,060.36 | 0.2486 |

Linear Regression achieved the lowest RMSE among the evaluated regression models.

### Classification comparison

| Model | Accuracy | Weighted precision | Weighted recall | Weighted F1 |
|---|---:|---:|---:|---:|
| K-Nearest Neighbors | 0.3417 | 0.3402 | 0.3417 | 0.3392 |
| Decision Tree | 0.3250 | 0.3270 | 0.3250 | 0.3161 |
| Random Forest | 0.2917 | 0.2940 | 0.2917 | 0.2915 |
| Logistic Regression | 0.2750 | 0.2756 | 0.2750 | 0.2747 |

KNN achieved the highest weighted F1-score among the evaluated classification models. The classification scores are modest, so the results should be treated as a learning exercise rather than a production-ready prediction system.

## Deliverables

- [Execution and results report](outputs/WEEK2_TRAINING_RESULTS.md)
- [Regression model comparison CSV](outputs/week2_regression_model_comparison.csv)
- [Classification model comparison CSV](outputs/week2_classification_model_comparison.csv)
- [Confusion matrix CSV](outputs/week2_confusion_matrix.csv)
- [Training script](train_week2_models.py)
- [Supervised ML notebook](Week2_Supervised_ML_Models.ipynb)

## Learning outcomes

Through this task, I practised selecting supervised algorithms for regression and classification, preparing mixed-type data, splitting data for evaluation, training multiple models, comparing performance metrics, and interpreting a confusion matrix. I also used GitHub Actions to run the training workflow reproducibly and store the generated results in the repository.

## Responsible-use note

This repository uses simulated HR data for educational purposes. The dataset and model outputs are not validated for real-world employment, hiring, promotion, performance, or termination decisions. The results should not be interpreted as evidence of a reliable HR decision-making model.
