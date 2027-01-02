# Machine Learning Model Evaluation

## 1. Project Information

- Project Name: DevInsight AI Lite
- Student Name: Nibal Ahmad Saleh Jaber
- Student ID: 202310540
- University: Jadara University

## 2. Objective

The objective of the machine learning model is to
automatically classify software issues into predefined
categories based on their textual descriptions.

The model assists users in organizing software issues
and reducing manual classification effort.

## 3. Dataset Description

The dataset contains 150 synthetic software issue
reports distributed across five categories.

| Category | Samples |
|----------|---------|
| Authentication | 30 |
| Database | 30 |
| Performance | 30 |
| User Interface | 30 |
| Other | 30 |
| Total | 150 |

### Dataset Characteristics

- Language: English
- Data Type: Text
- Dataset Source: Synthetic issue reports
- Number of Classes: 5
- Total Records: 150

[View Dataset](../../data/issues_dataset.csv)

## 4. Data Splitting

The dataset was divided into training and testing
sets to evaluate the model on unseen data.

| Parameter | Value |
|-----------|-------|
| Training Samples | 120 |
| Testing Samples | 30 |
| Training Percentage | 80% |
| Testing Percentage | 20% |
| Random State | 42 |

The testing dataset was reserved for model evaluation.

## 5. Machine Learning Pipeline

The classification pipeline consists of two main
components.

### 5.1 TF-IDF Vectorization

TF-IDF stands for Term Frequency-Inverse Document
Frequency.

It converts textual issue reports into numerical
features that represent the importance of words
within the training dataset.

### 5.2 Logistic Regression

Logistic Regression is a supervised machine learning
algorithm used to predict issue categories.

It was selected because of its suitability for
text classification and relatively low computational
requirements.

## 6. Baseline Comparison

A majority-class baseline was used to evaluate
whether the trained model provides meaningful
improvements.

| Model | Accuracy |
|-------|----------|
| Baseline Classifier | 20.00% |
| Logistic Regression | 86.67% |

The trained model improved accuracy by
66.67 percentage points compared with the baseline.

## 7. Overall Evaluation Results

| Metric | Result |
|--------|--------|
| Accuracy | 86.67% |
| Precision | 89.17% |
| Recall | 86.67% |
| F1 Score | 86.95% |

### Prediction Summary

| Result | Count |
|--------|-------|
| Total Predictions | 30 |
| Correct Predictions | 26 |
| Incorrect Predictions | 4 |
| Error Rate | 13.33% |

## 8. Classification Report

| Category | Precision | Recall | F1 Score | Support |
|----------|-----------|--------|----------|---------|
| Authentication | 1.00 | 0.67 | 0.80 | 6 |
| Database | 1.00 | 1.00 | 1.00 | 6 |
| Other | 0.62 | 0.83 | 0.71 | 6 |
| Performance | 0.83 | 0.83 | 0.83 | 6 |
| User Interface | 1.00 | 1.00 | 1.00 | 6 |
| Macro Average | 0.89 | 0.87 | 0.87 | 30 |
| Weighted Average | 0.89 | 0.87 | 0.87 | 30 |

## 9. Evaluation Metrics

### Accuracy

The proportion of correctly classified issues
among all tested issues.

### Precision

The proportion of predicted positive classifications
that are correct for a given category.

### Recall

The proportion of actual issues in a category
that the model correctly identifies.

### F1 Score

The harmonic mean of precision and recall.

### Support

The number of actual testing samples belonging
to each category.

## 10. Confusion Matrix

The confusion matrix illustrates the relationship
between actual and predicted issue categories.

![Confusion Matrix](../../ml/results/confusion_matrix.png)

## 11. Performance Chart

The following chart presents the model evaluation
results.

![Performance Chart](../../ml/results/performance_chart.png)

## 12. Error Analysis

The model incorrectly classified four out of
thirty testing samples.

### Authentication

- Four out of six samples were classified correctly.
- Two samples were incorrectly classified.
- Recall reached 66.67%.

### Database

- All six testing samples were classified correctly.
- Precision and recall reached 100% on this test set.

### Other

- Five out of six samples were classified correctly.
- The category achieved the lowest precision.
- Three reports from other categories were
  incorrectly predicted as Other.

### Performance

- Five out of six samples were classified correctly.
- One sample was incorrectly classified.

### User Interface

- All six testing samples were classified correctly.
- Precision and recall reached 100% on this test set.

### Possible Causes of Errors

- Similar vocabulary between categories.
- Ambiguous issue descriptions.
- Limited training examples.
- Broad meaning of the Other category.

Detailed incorrect predictions are available
in the error analysis file.

[View Classification Errors](../../ml/results/errors.csv)

## 13. Model Integration

The trained machine learning pipeline is saved
using Joblib and loaded by the FastAPI application.

When a user creates an issue through the web
interface, the system predicts its category
and displays the result on the dashboard.

### Verified Example

| Field | Value |
|-------|-------|
| Issue Title | Database Connection Error |
| Priority | High |
| Predicted Category | Database |
| Expected Category | Database |
| Result | Correct |

## 14. Duplicate Detection

The application uses TF-IDF and cosine similarity
to identify potentially duplicate software issues.

| Parameter | Value |
|-----------|-------|
| Similarity Method | Cosine Similarity |
| Text Representation | TF-IDF |
| Similarity Threshold | 0.60 |

Similar issues meeting the configured threshold
can be presented as duplicate suggestions.

Duplicate detection is evaluated separately
from issue classification.

## 15. Reproducibility

Install the required dependencies:

    python -m pip install -r requirements.txt

Run the training script:

    python ml/train_model.py

### Project Resources

- [Training Script](../../ml/train_model.py)
- [Training Dataset](../../data/issues_dataset.csv)
- [Evaluation Results](../../ml/results/evaluation.txt)
- [Predictions](../../ml/results/predictions.csv)
- [Classification Errors](../../ml/results/errors.csv)
- [Confusion Matrix](../../ml/results/confusion_matrix.png)
- [Performance Chart](../../ml/results/performance_chart.png)
- [Dependencies](../../requirements.txt)

## 16. Model Limitations

- Small synthetic dataset.
- Only 30 held-out testing samples.
- Limited vocabulary diversity.
- English language support only.
- Possible incorrect predictions.
- Limited ability to understand contextual meaning.
- Real-world performance remains unverified.

## 17. Future Improvements

- Increase dataset size.
- Collect permitted real-world issue reports.
- Support Arabic text classification.
- Evaluate additional classification algorithms.
- Improve text preprocessing.
- Evaluate duplicate detection using labeled pairs.
- Perform cross-validation during model development.

## 18. Conclusion

The machine learning classifier achieved an accuracy
of 86.67% on the held-out synthetic testing dataset.

The model outperformed the baseline classifier,
which achieved 20.00% accuracy.

The results demonstrate the potential of machine
learning for automated software issue classification.

Further evaluation using larger and more diverse
datasets is recommended.