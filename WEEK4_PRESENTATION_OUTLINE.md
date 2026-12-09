# Week 4 Capstone Presentation — HR Analytics Clustering API

## Slide 1 — Title
AI Project Deployment & Capstone: HR Analytics Clustering API  
Python • scikit-learn • Joblib • FastAPI

## Slide 2 — Problem and Goal
Demonstrate an end-to-end machine-learning deployment workflow using simulated HR records. The API returns an exploratory cluster assignment for numeric inputs.

## Slide 3 — Dataset and Features
Simulated dataset; numeric inputs: age, years of experience, performance rating, attendance percentage, leave days, and annual salary. No real employee records are used.

## Slide 4 — Preprocessing
Convert numeric columns, mark invalid values as missing, impute with the median, and standardize features with StandardScaler.

## Slide 5 — Model Training
K-Means clustering with two clusters and a fixed random seed. The preprocessing and model steps are combined in one scikit-learn Pipeline.

## Slide 6 — Model Serialization
Joblib saves the fitted pipeline to `artifacts/hr_clustering_pipeline.joblib`. The API loads the same artifact for inference.

## Slide 7 — API Design
FastAPI endpoints: GET `/`, GET `/health`, POST `/predict`. Swagger documentation is available at `/docs`.

## Slide 8 — Testing
Train the model, check health status, submit a valid JSON request, and verify input validation for invalid values.

## Slide 9 — Deployment
Render Blueprint configuration in `render.yaml`; build installs dependencies and trains the model, start launches Uvicorn, and health checks call `/health`.

## Slide 10 — Conclusion and Responsible Use
The capstone demonstrates preprocessing, training, serialization, API development, testing, and deployment configuration. Cluster labels are exploratory only and must never be used for hiring, firing, promotion, compensation, or other employment decisions.
