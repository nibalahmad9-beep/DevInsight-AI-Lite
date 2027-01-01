from pathlib import Path

import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.dummy import DummyClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)


# =====================================
# 1. Project Paths
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "issues_dataset.csv"

MODEL_DIR = BASE_DIR / "ml" / "models"

RESULTS_DIR = BASE_DIR / "ml" / "results"

MODEL_DIR.mkdir(parents=True, exist_ok=True)

RESULTS_DIR.mkdir(parents=True, exist_ok=True)


# =====================================
# 2. Load Dataset
# =====================================

data = pd.read_csv(DATA_PATH)

print("===================================")
print("      DevInsight AI Lite")
print("      Machine Learning")
print("===================================")

print("\nOriginal Dataset Size:", len(data))

print("\nMissing Values:")

print(data.isnull().sum())


# =====================================
# 3. Data Cleaning
# =====================================

data = data.dropna(
    subset=["text", "category"]
).copy()

data["text"] = data["text"].str.strip()

data["category"] = data["category"].str.strip()

data = data[
    (data["text"] != "") &
    (data["category"] != "")
].copy()

data["normalized_text"] = (
    data["text"]
    .str.lower()
    .str.replace(r"\s+", " ", regex=True)
)

data = data.drop_duplicates(
    subset=["normalized_text"]
)

print("\nCleaned Dataset Size:", len(data))

print("\nCategory Distribution:")

print(data["category"].value_counts())


# =====================================
# 4. Prepare Features and Labels
# =====================================

X = data["text"]

y = data["category"]


# =====================================
# 5. Split Dataset
# =====================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Samples:", len(X_train))

print("Testing Samples:", len(X_test))


# Save dataset split
data.loc[X_train.index, ["text", "category"]].to_csv(
    RESULTS_DIR / "training_data.csv",
    index=False
)

data.loc[X_test.index, ["text", "category"]].to_csv(
    RESULTS_DIR / "testing_data.csv",
    index=False
)


# =====================================
# 6. Baseline Model
# =====================================

baseline = DummyClassifier(
    strategy="most_frequent"
)

baseline.fit(X_train, y_train)

baseline_predictions = baseline.predict(X_test)

baseline_accuracy = accuracy_score(
    y_test,
    baseline_predictions
)

print("\nBaseline Accuracy:")

print(f"{baseline_accuracy * 100:.2f}%")


# =====================================
# 7. Machine Learning Pipeline
# =====================================

model = Pipeline([

    (
        "tfidf",
        TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2)
        )
    ),

    (
        "classifier",
        LogisticRegression(
            max_iter=1000,
            random_state=42
        )
    )

])


# =====================================
# 8. Train Model
# =====================================

print("\nTraining model...")

model.fit(X_train, y_train)

print("Model trained successfully.")


# =====================================
# 9. Make Predictions
# =====================================

predictions = model.predict(X_test)


# =====================================
# 10. Evaluate Model
# =====================================

accuracy = accuracy_score(
    y_test,
    predictions
)

precision = precision_score(
    y_test,
    predictions,
    average="weighted",
    zero_division=0
)

recall = recall_score(
    y_test,
    predictions,
    average="weighted",
    zero_division=0
)

f1 = f1_score(
    y_test,
    predictions,
    average="weighted",
    zero_division=0
)


print("\n===================================")
print("       Model Evaluation")
print("===================================")

print(f"Accuracy:  {accuracy * 100:.2f}%")

print(f"Precision: {precision * 100:.2f}%")

print(f"Recall:    {recall * 100:.2f}%")

print(f"F1 Score:  {f1 * 100:.2f}%")


# =====================================
# 11. Classification Report
# =====================================

report = classification_report(
    y_test,
    predictions,
    zero_division=0
)

print("\nClassification Report:")

print(report)


# =====================================
# 12. Save Evaluation Results
# =====================================

with open(
    RESULTS_DIR / "evaluation.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("DevInsight AI Lite\n")

    file.write("Machine Learning Evaluation\n\n")

    file.write(f"Dataset Size: {len(data)}\n")

    file.write(f"Training Size: {len(X_train)}\n")

    file.write(f"Testing Size: {len(X_test)}\n")

    file.write("Random State: 42\n\n")

    file.write(
        f"Baseline Accuracy: {baseline_accuracy * 100:.2f}%\n"
    )

    file.write(f"Accuracy: {accuracy * 100:.2f}%\n")

    file.write(f"Precision: {precision * 100:.2f}%\n")

    file.write(f"Recall: {recall * 100:.2f}%\n")

    file.write(f"F1 Score: {f1 * 100:.2f}%\n\n")

    file.write(report)


# =====================================
# 13. Confusion Matrix
# =====================================

labels = sorted(y.unique())

cm = confusion_matrix(
    y_test,
    predictions,
    labels=labels
)

plt.figure(figsize=(11, 8))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=labels,
    yticklabels=labels,
    linewidths=1
)

plt.title(
    "DevInsight AI Lite - Confusion Matrix",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Predicted Category")

plt.ylabel("Actual Category")

plt.xticks(rotation=30)

plt.yticks(rotation=0)

plt.tight_layout()

plt.savefig(
    RESULTS_DIR / "confusion_matrix.png",
    dpi=300
)

plt.close()


# =====================================
# 14. Performance Chart
# =====================================

metrics = [
    "Accuracy",
    "Precision",
    "Recall",
    "F1 Score"
]

values = [
    accuracy * 100,
    precision * 100,
    recall * 100,
    f1 * 100
]

colors = [
    "#2563eb",
    "#10b981",
    "#f59e0b",
    "#7c3aed"
]

plt.figure(figsize=(10, 6))

bars = plt.bar(
    metrics,
    values,
    color=colors,
    width=0.6
)

plt.title(
    "DevInsight AI Lite - Model Performance",
    fontsize=16,
    fontweight="bold"
)

plt.ylabel("Percentage (%)")

plt.ylim(0, 110)

for bar in bars:

    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 2,
        f"{height:.2f}%",
        ha="center",
        fontweight="bold"
    )

plt.tight_layout()

plt.savefig(
    RESULTS_DIR / "performance_chart.png",
    dpi=300
)

plt.close()


# =====================================
# 15. Error Analysis
# =====================================

results = pd.DataFrame({

    "Text": X_test.to_numpy(),

    "Actual": y_test.to_numpy(),

    "Predicted": predictions

})

results.to_csv(
    RESULTS_DIR / "predictions.csv",
    index=False
)

errors = results[
    results["Actual"] != results["Predicted"]
]

errors.to_csv(
    RESULTS_DIR / "errors.csv",
    index=False
)

print("\nIncorrect Predictions:", len(errors))


# =====================================
# 16. Save Trained Model
# =====================================

joblib.dump(
    model,
    MODEL_DIR / "issue_classifier.joblib"
)

print("\nModel saved successfully.")

print("Evaluation results saved successfully.")

print("Charts generated successfully.")

print("\nTraining completed.")