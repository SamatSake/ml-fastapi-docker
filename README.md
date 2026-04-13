# ML FastAPI Docker Project

## Steps to Run

### Train model
python train.py

### Run locally
uvicorn main:app --reload

### Docker
docker build -t ml-fastapi-app .
docker run -p 8000:8000 ml-fastapi-app

## Endpoints

GET /
Returns API status

POST /predict

Example:
{
  "features": [5.1, 3.5, 1.4, 0.2]
}