import json
from issue import Issue


# 1. Validate issue data
def validate_issue(data, used_ids):

    if not isinstance(data, dict):
        return False

    if type(data.get("id")) is not int:
        return False

    if data["id"] <= 0:
        return False

    if data["id"] in used_ids:
        return False

    if not isinstance(data.get("title"), str):
        return False

    if not data["title"].strip():
        return False

    if data.get("priority") not in ["High", "Medium", "Low"]:
        return False

    if data.get("status") not in ["Open", "Closed"]:
        return False

    return True


# 2. Load issues from JSON file
def load_issues(filename):

    issues = []
    used_ids = set()

    with open(filename, "r", encoding="utf-8-sig") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("Invalid data format.")

    for item in data:

        if validate_issue(item, used_ids):

            issue = Issue(
                item["id"],
                item["title"].strip(),
                item["priority"],
                item["status"]
            )

            issues.append(issue)

            used_ids.add(item["id"])

        else:
            print("Invalid or duplicate issue:", item)

    return issues


# 3. Search issues by title
def search_issues(issues, keyword):

    results = []

    for issue in issues:

        if keyword.lower() in issue.title.lower():
            results.append(issue)

    return results


# 4. Sort issues by priority
def sort_issues(issues):

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    return sorted(
        issues,
        key=lambda issue: priority_order[issue.priority]
    )


# 5. Generate summary
def generate_summary(issues):

    total = len(issues)

    open_count = 0
    closed_count = 0

    for issue in issues:

        if issue.status == "Open":
            open_count += 1

        elif issue.status == "Closed":
            closed_count += 1

    return {
        "Total": total,
        "Open": open_count,
        "Closed": closed_count
    }