# Week 5 - Applied Machine Learning

## DevInsight AI Lite

### Student Information

- Name: Nibal Ahmad Saleh Jaber
- University: Jadara University
- Major: Software Engineering

## 1. Introduction

This week focuses on developing a machine
learning model capable of automatically
classifying software issues based on their
text descriptions.

The model uses Natural Language Processing
techniques to convert text into numerical
features and predict issue categories.

## 2. Objectives

- Prepare and clean a labeled dataset.
- Convert text into numerical features.
- Train a classification model.
- Evaluate model performance.
- Compare the model with a baseline.
- Analyze incorrect predictions.
- Save the trained model for future integration.

## 3. Dataset Description

The dataset contains 150 synthetic software
issue descriptions distributed across five
categories.

| Category | Number of Samples |
|---|---:|
| Authentication | 30 |
| Database | 30 |
| User Interface | 30 |
| Performance | 30 |
| Other | 30 |
| Total | 150 |

### Dataset Source

The dataset consists of fictional software
issues generated for educational purposes
with AI assistance.

No external dataset or personal information
was used.

### Labeling Rules

- Authentication: Login, registration and access issues.
- Database: Data storage and database operations.
- User Interface: Visual and interaction problems.
- Performance: Speed and resource consumption issues.
- Other: Issues outside the four main categories.

## 4. Technologies Used

- Python
- Pandas
- Scikit-learn
- Joblib
- Matplotlib
- Seaborn

## 5. Data Preprocessing

The following preprocessing steps were applied:

- Remove missing values.
- Remove empty descriptions.
- Remove exact duplicates after normalization.
- Remove unnecessary whitespace.
- Convert text into TF-IDF features.

The TF-IDF vectorizer was fitted only on
training data through a Scikit-learn pipeline.

## 6. Dataset Splitting

The dataset was divided using train_test_split
with stratified sampling.

| Parameter | Value |
|---|---:|
| Total Samples | 150 |
| Training Samples | 120 |
| Testing Samples | 30 |
| Training Percentage | 80% |
| Testing Percentage | 20% |
| Random State | 42 |

Each category contains six testing samples.

## 7. Machine Learning Algorithm

### TF-IDF

Term Frequency-Inverse Document Frequency
converts textual information into numerical
features according to the importance of words
and word combinations.

### Logistic Regression

Logistic Regression was selected as a
lightweight supervised classification algorithm.

The classifier predicts one of five software
issue categories.

### Model Configuration

- Algorithm: Logistic Regression
- Maximum Iterations: 1000
- Random State: 42
- Feature Extraction: TF-IDF
- N-gram Range: 1 to 2

## 8. Machine Learning Workflow

```mermaid
flowchart TD
    A[Load Dataset] --> B[Data Cleaning]
    B --> C[Stratified Data Split]
    C --> D[Training Data]
    C --> E[Testing Data]
    D --> F[Fit TF-IDF]
    F --> G[Train Logistic Regression]
    G --> H[Evaluate Model]
    E --> H
    D --> I[Train Baseline]
    I --> J[Evaluate Baseline]
    E --> J
    H --> K[Compare Results]
    J --> K
    K --> L[Error Analysis]
    L --> M[Save Model and Results]
```

## 9. Baseline Comparison

A DummyClassifier using the most frequent
class strategy was used as the baseline.

| Model | Accuracy |
|---|---:|
| Dummy Classifier | 20.00% |
| Logistic Regression | 86.67% |

The trained model improved accuracy by
66.67 percentage points compared with
the baseline model.

Both models were evaluated using the
same testing dataset.

## 10. Model Evaluation Results

The model was evaluated using 30 held-out
testing samples.

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 86.67% |
| Weighted Precision | 89.17% |
| Weighted Recall | 86.67% |
| Weighted F1 Score | 86.95% |

### Classification Report

| Category | Precision | Recall | F1 Score | Support |
|---|---:|---:|---:|---:|
| Authentication | 1.00 | 0.67 | 0.80 | 6 |
| Database | 1.00 | 1.00 | 1.00 | 6 |
| Other | 0.62 | 0.83 | 0.71 | 6 |
| Performance | 0.83 | 0.83 | 0.83 | 6 |
| User Interface | 1.00 | 1.00 | 1.00 | 6 |

### Prediction Summary

- Total predictions: 30
- Correct predictions: 26
- Incorrect predictions: 4

## 11. Performance Chart

![Model Performance](../../ml/results/performance_chart.png)

The chart presents accuracy, weighted precision,
weighted recall and weighted F1-score.

## 12. Confusion Matrix

![Confusion Matrix](../../ml/results/confusion_matrix.png)

The confusion matrix compares actual categories
with predicted categories.

Diagonal values represent correct predictions,
while other values represent classification errors.

## 13. Error Analysis

The model incorrectly classified four issues
out of thirty testing samples.

| Actual Category | Incorrect Predictions |
|---|---:|
| Authentication | 2 |
| Database | 0 |
| Other | 1 |
| Performance | 1 |
| User Interface | 0 |

Authentication achieved a recall of 66.67%,
indicating that two authentication issues
were assigned to incorrect categories.

The Other category achieved the lowest
precision of 0.62.

A possible explanation is that this category
contains different types of software problems
with overlapping vocabulary.

Database and User Interface achieved perfect
classification on their six test examples each.

Detailed incorrect predictions are available
in the error analysis file.

[View Incorrect Predictions](../../ml/results/errors.csv)

## 14. Model Limitations

- The dataset is relatively small.
- The examples are synthetic.
- Similar wording may appear across data splits.
- Near-duplicate examples require further review.
- Each category contains only six test samples.
- The model currently supports English text.
- Real-world performance may differ from
  the reported evaluation results.

Future improvements include collecting more
diverse data, grouping similar examples before
splitting and evaluating on independent data.

## 15. Model Storage

The trained pipeline was saved using Joblib.

Model location:

    ml/models/issue_classifier.joblib

The saved pipeline contains the TF-IDF
vectorizer and Logistic Regression classifier.

## 16. Installation

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## 17. Training Instructions

Run the following command from the project root:

```bash
python ml/train_model.py
```

## 18. Prediction Instructions

Run the following command:

```bash
python ml/predict.py
```

Example input:

    Database connection failed

Expected category:

    Database

## 19. Evaluation Files

- [Dataset](../../data/issues_dataset.csv)
- [Training Data](../../ml/results/training_data.csv)
- [Testing Data](../../ml/results/testing_data.csv)
- [Evaluation Results](../../ml/results/evaluation.txt)
- [Predictions](../../ml/results/predictions.csv)
- [Incorrect Predictions](../../ml/results/errors.csv)
- [Training Code](../../ml/train_model.py)
- [Prediction Code](../../ml/predict.py)

## 20. Conclusion

The developed machine learning model achieved
an accuracy of 86.67% and a weighted F1-score
of 86.95% on the synthetic testing dataset.

The model outperformed the baseline accuracy
of 20.00%.

The trained classifier is prepared for
integration with the FastAPI application
during Week 6.