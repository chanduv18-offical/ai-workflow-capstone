import os
import logging
import joblib
import pandas as pd

from flask import Flask, request, jsonify

app = Flask(__name__)

BASE = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE, "models", "revenue_model.pkl")

logging.basicConfig(level=logging.INFO)

model = None

if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)


@app.route("/health")
def health():
    return jsonify({
        "status": "running",
        "model_loaded": model is not None
    })


@app.route("/predict", methods=["POST"])
def predict():
    if model is None:
        return jsonify({"error": "Model not loaded"}), 503

    data = request.get_json()

    try:
        date = pd.to_datetime(data["date"])

        features = pd.DataFrame([{
            "country": data["country"],
            "year": date.year,
            "month": date.month,
            "day": date.day,
            "dayofweek": date.dayofweek
        }])

        prediction = float(model.predict(features)[0])

        return jsonify({
            "predicted_revenue": prediction
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)