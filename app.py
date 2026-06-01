from fastapi import FastAPI
import joblib
import pandas as pd
import numpy as np

app = FastAPI()

model = joblib.load("models\house_price__xgb_model.pkl")

@app.get("/")
def home():
    return {"message": "House Price Prediction API"}

@app.post("/predict")
def predict(features: dict):

    input_data = {
        col: 0
        for col in model.feature_names_in_
    }

    input_data.update(features)

    df = pd.DataFrame([input_data])

    prediction = model.predict(df)

    price = np.exp(prediction[0])

    return {
        "predicted_price": round(float(price), 2)
    }