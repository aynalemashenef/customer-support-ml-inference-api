
import os
import json
import joblib
import numpy as np

def model_fn(model_dir):
    model_path = os.path.join(model_dir, "model.joblib")
    return joblib.load(model_path)

def input_fn(request_body, content_type):
    if content_type == "text/plain":
        return request_body.decode("utf-8").strip()

    raise ValueError("Unsupported content type: " + content_type)

def predict_fn(input_data, model):
    prediction = model.predict([input_data])[0]

    confidence = None
    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba([input_data])[0]
        confidence = float(np.max(probabilities))

    return {
        "predicted_category": str(prediction),
        "confidence": confidence
    }

def output_fn(prediction, accept):
    if accept == "application/json":
        return json.dumps(prediction), "application/json"

    raise ValueError("Unsupported accept type: " + accept)
