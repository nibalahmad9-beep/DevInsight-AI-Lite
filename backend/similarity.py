from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.metrics.pairwise import cosine_similarity


# =====================================
# Similarity Configuration
# =====================================

SIMILARITY_THRESHOLD = 0.60


# =====================================
# Calculate Text Similarity
# =====================================

def calculate_similarity(text1, text2):

    if not text1 or not text2:
        return 0.0

    text1 = text1.strip().lower()
    text2 = text2.strip().lower()

    if not text1 or not text2:
        return 0.0

    if text1 == text2:
        return 1.0

    try:

        vectorizer = TfidfVectorizer()

        vectors = vectorizer.fit_transform(
            [text1, text2]
        )

        similarity = cosine_similarity(
            vectors[0],
            vectors[1]
        )[0][0]

        return min(1.0, float(similarity))

    except ValueError:

        return 0.0


# =====================================
# Find Duplicate Issues
# =====================================

def find_duplicates(
    title,
    description,
    existing_issues,
    current_issue_id=None
):

    duplicates = []

    new_text = f"{title} {description}"

    for issue in existing_issues:

        # Prevent comparing an issue with itself
        if issue.issue_id == current_issue_id:
            continue

        existing_text = (
            f"{issue.title} {issue.description}"
        )

        similarity = calculate_similarity(
            new_text,
            existing_text
        )

        if similarity >= SIMILARITY_THRESHOLD:

            duplicates.append({

                "issue_id": issue.issue_id,

                "title": issue.title,

                "similarity_score": round(
                    similarity, 4
                ),

                "similarity_percentage": round(
                    similarity * 100, 2
                )
            })

    # Sort results from highest to lowest similarity
    duplicates.sort(
        key=lambda item: item["similarity_score"],
        reverse=True
    )

    return duplicates


# =====================================
# Test Similarity
# =====================================

if __name__ == "__main__":

    print("===================================")

    print("     DevInsight AI Lite")

    print("     Duplicate Detection")

    print("===================================")

    text1 = input("\nEnter first issue: ")

    text2 = input("Enter second issue: ")

    score = calculate_similarity(
        text1,
        text2
    )

    print(
        f"\nSimilarity Score: {score * 100:.2f}%"
    )

    if score >= SIMILARITY_THRESHOLD:

        print("Possible duplicate issue detected.")

    else:

        print("No duplicate detected.")