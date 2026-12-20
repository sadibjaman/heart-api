# Heart Disease Prediction API
Onrender link: https://heart-api-e1w5.onrender.com/
FastAPI service serving a Random Forest classifier trained on the
[Heart Disease Dataset](https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset).
Dockerized and deployed on Render.

**Live URL:** `<your-render-url>`  |  **Docs:** `<your-render-url>/docs`

## Endpoints
| Method | Path | Description |
|---|---|---|
| GET | `/health` | Health check |
| GET | `/info` | Model type and feature list |
| POST | `/predict` | Returns `heart_disease` (true/false) and `probability` |

## Run locally
```bash
docker-compose build
docker-compose up
# http://localhost:8000/docs
```

## Retrain the model
```bash
pip install -r requirements.txt
# put heart.csv in data/
python train.py
```

## Example request
```bash
curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" \
  -d '{"age":52,"sex":1,"cp":0,"trestbps":125,"chol":212,"fbs":0,"restecg":1,"thalach":168,"exang":0,"oldpeak":1.0,"slope":2,"ca":2,"thal":3}'
```
## or onrender option (may take 10/15 seconds)
```bash
 $body = '{"age":52,"sex":1,"cp":0,"trestbps":125,"chol":212,"fbs":0,"restecg":1,"thalach":168,"exang":0,"oldpeak":1.0,"slope":2,"ca":2,"thal":3}'
PS D:\SYNAPSE\heart-api> Invoke-RestMethod -Method Post -Uri "https://heart-api-e1w5.onrender.com/predict" -ContentType "application/json" -Body $body
```
