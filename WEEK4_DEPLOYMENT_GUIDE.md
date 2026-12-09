# Week 4 — AI Project Deployment & Capstone

## Capstone
**HR Analytics Clustering API** — an educational FastAPI service that loads a serialized scikit-learn K-Means pipeline and returns an exploratory cluster ID for supplied numeric feature values.

> The repository dataset is simulated. Cluster IDs are similarity groupings only—not employee ratings, risk scores, or recommendations. Do not use this system for hiring, firing, promotion, compensation, or other employment decisions.

## Architecture
1. Read the simulated HR CSV.
2. Clean numeric inputs and handle invalid values.
3. Build a scikit-learn Pipeline with median imputation, standard scaling, and K-Means.
4. Train the pipeline and serialize it with Joblib to `artifacts/hr_clustering_pipeline.joblib`.
5. Load the artifact in FastAPI.
6. Expose `/health`, `/`, and `/predict` endpoints.
7. Deploy with the included Render Blueprint.

## Run locally (macOS / Windows)
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python train_week4_model.py
uvicorn app:app --reload
``
Open `http://127.0.0.1:8000/docs` for interactive API documentation.

## Example request
POST `/predict`
```json
{
  "age":  thirty,
  "years_of_experience": 8,
  "performance_rating": 3,
  "attendance_percentage": 92.5,
  "leave_days": 12,
  "annual_salary_inr": 65000
}
``
Replace the illustrative word `thirty` with the number `30` in the actual JSON request.

## Example response
```json
{
  "cluster_id": 0,
  "interpretation": "Exploratory similarity group only; not a measure of employee quality or suitability.",
  "disclaimer": "Simulated-data educational demo. Do not use for hiring, firing, promotion, pay, or other employment decisions."
}
``
The cluster ID is produced by the trained model and may differ if the data or model configuration changes.

## Deploy to Render
1. Push this repository to GitHub.
2. Sign in to Render and choose **New > Blueprint**.
3. Connect this repository and allow Render to read `render.yaml`.
4. Review the service settings and deploy.
5. After deployment, open the service URL and verify `/health` and `/docs`.
6. Test `POST /predict` with the example numeric request.

The repository includes deployment configuration; a live public URL is only available after the owner completes deployment in their Render account.

## Testing checklist
- [ ] `python train_week4_model.py` creates the Joblib artifact.
- [ ] `/health` returns status `ok` and model_available `true`.
- [ ] `/docs` opens the Swagger UI.
- [ ] Valid input to `/predict` returns a cluster ID.
- [ ] Out-of-range values are rejected by request validation.
- [ ] Render deployment health check passes.

## Deliverables
- `train_week4_model.py` — preprocessing, training, serialization.
- `app.py` — FastAPI prediction service.
- `render.yaml` — deployment configuration.
- `artifacts/hr_clustering_pipeline.joblib` — generated model artifact (created during build/run; not committed).
- `WEEK4_DEPLOYMENT_GUIDE.md` — run and deployment documentation.

## Limitations
This is a learning prototype using a small synthetic dataset. K-Means cluster numbers are arbitrary labels and do not have inherent meaning. The API is not an HR decision-support product and has not been validated for real-world use.
