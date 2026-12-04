# Week 2 — Supervised ML: executed results\n\n- Source dataset rows: 612; rows after duplicate removal: 600\n- Regression training/test rows: 462/116\n- Regression metrics: MAE and RMSE (INR; lower is better), R² (higher is better).\n\n## Regression comparison\n\n| Model               |    MAE_INR |   RMSE_INR |     R2 |
|:--------------------|-----------:|-----------:|-------:|
| Linear Regression   | 10739.8291 | 13719.0171 | 0.4517 |
| Random Forest       | 11201.6144 | 14336.4747 | 0.4013 |
| K-Nearest Neighbors | 12170.5172 | 15207.2084 | 0.3264 |
| Decision Tree       | 11797.7392 | 16060.3564 | 0.2486 |\n\n## Classification comparison\n\n| Model               |   Accuracy |   Precision_weighted |   Recall_weighted |   F1_weighted |
|:--------------------|-----------:|---------------------:|------------------:|--------------:|
| K-Nearest Neighbors |     0.3417 |               0.3402 |            0.3417 |        0.3392 |
| Decision Tree       |     0.3250 |               0.3270 |            0.3250 |        0.3161 |
| Random Forest       |     0.2917 |               0.2940 |            0.2917 |        0.2915 |
| Logistic Regression |     0.2750 |               0.2756 |            0.2750 |        0.2747 |\n\nBest regression by RMSE: **Linear Regression**.\nBest classification by weighted F1: **K-Nearest Neighbors**.\n\nDataset is simulated; educational use only, not for employment decisions.\n