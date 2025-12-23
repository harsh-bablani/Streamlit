from fastapi import FastAPI
import joblib
import pandas as pd
import os

# 1️⃣ Create FastAPI app FIRST
app = FastAPI(title="Churn Prediction API")

# 2️⃣ Load model safely using absolute path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "churn_model.pkl")

model = joblib.load(MODEL_PATH)

# 3️⃣ Health check endpoint
@app.get("/")
def home():
    return {"message": "Churn Prediction API is running"}

# 4️⃣ Prediction endpoint
@app.post("/predict")
def predict(data: dict):
    input_df = pd.DataFrame([data])

    # Align input features with training features
    model_features = model.feature_names_in_

    for col in model_features:
        if col not in input_df.columns:
            input_df[col] = 0

    input_df = input_df[model_features]

    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1]

    return {
        "prediction": int(prediction),
        "churn_probability": round(float(probability), 2)
    }
