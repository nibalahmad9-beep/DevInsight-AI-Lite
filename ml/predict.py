from pathlib import Path

import joblib


# Model Path
BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = (
    BASE_DIR
    / "models"
    / "issue_classifier.joblib"
)


# Check Model
if not MODEL_PATH.exists():

    print("Model not found.")

    print("Please run train_model.py first.")

    raise SystemExit(1)


# Load Model
model = joblib.load(MODEL_PATH)


print("====================================")

print("       DevInsight AI Lite")

print("       AI Issue Classifier")

print("====================================")


while True:

    text = input(
        "\nEnter issue description or exit: "
    ).strip()

    if text.lower() == "exit":

        print("Program finished.")

        break

    if not text:

        print("Please enter a valid description.")

        continue

    prediction = model.predict([text])[0]

    probabilities = model.predict_proba([text])[0]

    confidence = max(probabilities) * 100

    print("\n--------------------------------")

    print("Issue:", text)

    print("Predicted Category:", prediction)

    print(f"Model Confidence: {confidence:.2f}%")

    print("--------------------------------")