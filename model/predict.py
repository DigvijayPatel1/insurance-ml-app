import pickle
import pandas as pd

#import the ml model
with open('model/model.pkl', 'rb') as f:
    model = pickle.load(f)

#MLFLOW
MODEL_VERSION = '1.0.0'

class_labels = model.classes_.tolist()

def predict_premium(data):
    input_df = pd.DataFrame([data])

    #predict the insurance premium category
    prediction = model.predict(input_df)[0]

    #get the probabilities for each category
    probabilities = model.predict_proba(input_df)[0]
    confidence = max(probabilities)

    #create mapping of class labels to probabilities
    class_probabilities = dict(zip(class_labels, map(lambda x: round(x, 4), probabilities)))

    return {
        "predicted_premium": prediction,
        "confidence": max(probabilities),
        "class_probabilities": dict(zip(class_labels, probabilities))
    }