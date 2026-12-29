from pathlib import Path

from operations import (
    load_issues,
    search_issues,
    sort_issues,
    generate_summary
)


def main():

    print("====================================")
    print("       DevInsight AI Lite")
    print("   Python Issue Processing Utility")
    print("====================================")

    filename = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "issues.json"
    )

    # Load issues
    try:
        issues = load_issues(filename)

    except (OSError, ValueError) as error:
        print("Cannot read issues:", error)
        return

    # Display all issues
    print("\n--- All Issues ---")

    for issue in issues:
        print(issue)

    # Sort issues
    print("\n--- Issues Sorted by Priority ---")

    sorted_issues = sort_issues(issues)

    for issue in sorted_issues:
        print(issue)

    # Generate summary
    print("\n--- Summary ---")

    summary = generate_summary(issues)

    print("Total Issues:", summary["Total"])
    print("Open Issues:", summary["Open"])
    print("Closed Issues:", summary["Closed"])

    # Search issues
    if issues:

        print("\n--- Search Issues ---")

        keyword = input("Enter search keyword: ").strip()

        if keyword:

            results = search_issues(issues, keyword)

            if results:

                print("\nSearch Results:")

                for issue in results:
                    print(issue)

            else:
                print("No matching issues found.")

        else:
            print("Search skipped.")

    else:
        print("No issues available.")

    print("\nProgram Finished.")


if __name__ == "__main__":
    main()