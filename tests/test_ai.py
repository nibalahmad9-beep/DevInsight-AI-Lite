from types import SimpleNamespace

from backend.ai_service import (
    predict_category,
    model_status
)

from backend.similarity import (
    calculate_similarity,
    find_duplicates
)


# =====================================
# 1. Test Model Loading
# =====================================

def test_model_loading():

    result = model_status()

    assert result["model_loaded"] is True


# =====================================
# 2. Test AI Classification
# =====================================

def test_ai_classification():

    result = predict_category(
        "Database connection failed"
    )

    assert result["category"] == "Database"

    assert 0 <= result["confidence"] <= 100


# =====================================
# 3. Test Empty Input
# =====================================

def test_empty_input():

    result = predict_category("")

    assert result["category"] is None

    assert result["confidence"] == 0.0


# =====================================
# 4. Test Identical Text
# =====================================

def test_identical_text():

    score = calculate_similarity(
        "Login Error",
        "Login Error"
    )

    assert score == 1.0


# =====================================
# 5. Test Different Text
# =====================================

def test_different_text():

    score = calculate_similarity(
        "Database connection failed",
        "Button color incorrect"
    )

    assert score == 0.0


# =====================================
# 6. Test Duplicate Detection
# =====================================

def test_duplicate_detection():

    existing_issue = SimpleNamespace(
        issue_id=1,
        title="Login Error",
        description="Cannot login"
    )

    duplicates = find_duplicates(
        "Login Error",
        "Cannot login",
        [existing_issue]
    )

    assert len(duplicates) == 1

    assert duplicates[0]["similarity_percentage"] == 100


# =====================================
# 7. Prevent Self Comparison
# =====================================

def test_self_comparison():

    existing_issue = SimpleNamespace(
        issue_id=1,
        title="Login Error",
        description="Cannot login"
    )

    duplicates = find_duplicates(
        "Login Error",
        "Cannot login",
        [existing_issue],
        current_issue_id=1
    )

    assert len(duplicates) == 0