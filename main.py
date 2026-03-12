from fastapi import FastAPI
from schema.user_input import UserInput
from model.predict import predict_premium
from fastapi.responses import JSONResponse
from model.predict import MODEL_VERSION, model

app = FastAPI()

# human readable       
@app.get('/')
def home():
    return {'message':'Insurance Premium Prediction API'}

# machine readable
@app.get('/health')
def health_check():
    return {
        'status': 'OK',
        'version': MODEL_VERSION,
        'model_loaded': model is not None
    }


@app.post("/predict")
def predict(data: UserInput):
    user_input = {
        "bmi": data.bmi,
        "lifestyle_risk": data.lifestyle_risk,
        "age_group": data.age_group,
        "income_lpa": data.income_lpa,
        "city_tier": data.city_tier,
        "occupation": data.occupation
    }

    try:
        prediction_result = predict_premium(user_input)
        return JSONResponse(content=prediction_result)

    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)