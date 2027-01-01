from pathlib import Path

import joblib


# =====================================
# Model Configuration
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = (
    BASE_DIR
    / "ml"
    / "models"
    / "issue_classifier.joblib"
)


# =====================================
# Load Trained Model
# =====================================

model = None

try:

    if MODEL_PATH.exists():

        model = joblib.load(MODEL_PATH)

        print("AI Model loaded successfully.")

    else:

        print("AI Model not found.")

except Exception as error:

    print("Error loading AI model:", error)


# =====================================
# Predict Issue Category
# =====================================

def predict_category(text: str):

    if not text or not text.strip():

        return {
            "category": None,
            "confidence": 0.0
        }

    if model is None:

        return {
            "category": None,
            "confidence": 0.0
        }

    prediction = model.predict([text])[0]

    probabilities = model.predict_proba([text])[0]

    confidence = max(probabilities) * 100

    return {
        "category": str(prediction),
        "confidence": round(float(confidence), 2)
    }


# =====================================
# Check Model Status
# =====================================

def model_status():

    return {
        "model_loaded": model is not None,
        "model_name": "Logistic Regression",
        "feature_extraction": "TF-IDF"
    }


# =====================================
# Test Model
# =====================================

if __name__ == "__main__":

    print("\nDevInsight AI Lite")

    print("AI Classification Service")

    print(model_status())

    text = input("\nEnter issue description: ")

    result = predict_category(text)

    print("\nPredicted Category:", result["category"])

    print("Confidence:", result["confidence"], "%")