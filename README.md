# Insurance Premium Prediction

A machine learning-powered web application that predicts insurance premium categories (Low, Medium, High) based on user demographics and lifestyle factors. Built with **FastAPI** for the backend API and **Streamlit** for the frontend UI.

## Features

- **ML-based prediction** using a pre-trained scikit-learn model
- **REST API** with health check and prediction endpoints
- **Interactive UI** via Streamlit for easy data entry
- **Feature engineering** — automatically computes BMI, lifestyle risk, age group, and city tier from raw inputs
- **Confidence scores** and per-class probabilities returned with each prediction
- **Docker support** for containerized deployment

## Project Structure

```
Insurance_Predication/
├── main.py                  # FastAPI application with API endpoints
├── frontend.py              # Streamlit UI
├── insurance.csv            # Training dataset
├── requirements.txt         # Python dependencies
├── Dockerfile               # Docker configuration
├── .gitignore
├── .dockerignore
├── config/
│   └── city_tier.py         # City tier classification (Tier 1/2/3)
├── model/
│   ├── model.pkl            # Pre-trained scikit-learn model
│   └── predict.py           # Prediction logic and model loading
└── schema/
    ├── user_input.py         # Pydantic input schema with computed fields
    └── prediction_response.py # Pydantic response schema
```

## Input Features

| Field | Type | Description |
|-------|------|-------------|
| `age` | int (0–100) | Age of the user |
| `weight` | float | Weight in kg |
| `height` | float (0–2.5) | Height in meters |
| `income_lpa` | float | Annual income in Lakhs Per Annum |
| `smoker` | bool | Whether the user smokes |
| `city` | string | City of residence (used to derive city tier) |
| `occupation` | string | One of: `retired`, `freelancer`, `student`, `government_job`, `business_owner`, `unemployed`, `private_job` |

### Derived Features (computed automatically)

- **BMI** — calculated from weight and height
- **Lifestyle Risk** — `high`, `medium`, or `low` based on smoking status and BMI
- **Age Group** — `young` (<25), `adult` (25–44), `middle_aged` (45–59), `senior` (60+)
- **City Tier** — 1 (metro), 2 (major city), or 3 (other) based on city name

## Getting Started

### Prerequisites

- Python 3.11+

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/DigvijayPatel1/insurance-ml-app.git
   cd Insurance_Predication
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # Linux/macOS
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

**Start the API server:**
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

**Start the Streamlit frontend** (in a separate terminal):
```bash
streamlit run frontend.py --server.port 8501
```

- API: http://localhost:8000
- API Docs (Swagger): http://localhost:8000/docs
- Frontend: http://localhost:8501

## API Endpoints

### `GET /`
Returns a welcome message.

### `GET /health`
Health check endpoint returning API status, model version, and model load state.

### `POST /predict`
Predicts the insurance premium category.

**Request body:**
```json
{
  "age": 30,
  "weight": 75.0,
  "height": 1.75,
  "income_lpa": 10.0,
  "smoker": false,
  "city": "Mumbai",
  "occupation": "private_job"
}
```

**Response:**
```json
{
  "predicted_premium": "Low",
  "confidence": 0.85,
  "class_probabilities": {
    "Low": 0.85,
    "Medium": 0.10,
    "High": 0.05
  }
}
```

## Docker

Build and run the container:
```bash
docker build -t insurance-prediction .
docker run -p 8000:8000 -p 8501:8501 insurance-prediction
```

This starts both the FastAPI server (port 8000) and Streamlit frontend (port 8501).

## Tech Stack

- **FastAPI** — REST API framework
- **Streamlit** — Frontend UI
- **scikit-learn** — ML model
- **pandas** — Data processing
- **Pydantic** — Input validation and feature engineering
- **Uvicorn** — ASGI server
- **Docker** — Containerization
