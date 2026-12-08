import os
import pandas as pd
import matplotlib.pyplot as plt

INPUT_FILE = "students.csv"
REPORT_FILE = "performance_report.csv"
ISSUES_FILE = "validation_issues.csv"
SUBJECTS = [
    "English", "Physics", "Chemistry",
    "Mathematics", "ComputerScience"
]
REQUIRED_COLUMNS = ["StudentID", "Name"] + SUBJECTS
MAX_TOTAL = len(SUBJECTS) * 100


def performance_band(percentage):
    if percentage >= 90:
        return "Excellent"
    elif percentage >= 75:
        return "Very Good"
    elif percentage >= 60:
        return "Good"
    elif percentage >= 40:
        return "Needs Improvement"
    return "Support Required"


def load_and_validate(filename):
    if not os.path.exists(filename):
        raise FileNotFoundError(f"Input file '{filename}' was not found.")

    data = pd.read_csv(filename)
    missing_columns = [
        col for col in REQUIRED_COLUMNS if col not in data.columns
    ]
    if missing_columns:
        raise ValueError(
            "Missing required columns: " + ", ".join(missing_columns)
        )

    data = data[REQUIRED_COLUMNS].copy()
    issues = []

    # Convert marks to numeric values.
    for subject in SUBJECTS:
        data[subject] = pd.to_numeric(data[subject], errors="coerce")

    # Check each row for missing details or invalid marks.
    valid_mask = data["StudentID"].notna() & data["Name"].notna()
    valid_mask &= data["StudentID"].astype(str).str.strip().ne("")
    valid_mask &= data["Name"].astype(str).str.strip().ne("")
    for subject in SUBJECTS:
        valid_mask &= data[subject].notna() & data[subject].between(0, 100)

    invalid_rows = data.loc[~valid_mask].copy()
    if not invalid_rows.empty:
        invalid_rows["Issue"] = "Missing detail or mark outside 0-100"
        issues.append(invalid_rows)

    duplicate_mask = valid_mask & data["StudentID"].duplicated(keep="first")
    if duplicate_mask.any():
        duplicate_rows = data.loc[duplicate_mask].copy()
        duplicate_rows["Issue"] = "Duplicate StudentID"
        issues.append(duplicate_rows)
        valid_mask &= ~duplicate_mask

    clean_data = data.loc[valid_mask].copy()

    if issues:
        pd.concat(issues, ignore_index=True).to_csv(
            ISSUES_FILE, index=False
        )
        print(f"Validation issues saved to {ISSUES_FILE}")
    else:
        print("Validation complete: no issues found.")

    if clean_data.empty:
        raise ValueError(
            "No valid student records remain after validation."
        )

    return clean_data


def analyse_students(data):
    result = data.copy()
    result["Total"] = result[SUBJECTS].sum(axis=1)
    result["Percentage"] = (result["Total"] / MAX_TOTAL) * 100
    result["Percentage"] = result["Percentage"].round(2)
    result["Category"] = result["Percentage"].apply(performance_band)
    result = result.sort_values(
        by=["Percentage", "Name"],
        ascending=[False, True]
    ).reset_index(drop=True)
    result.to_csv(REPORT_FILE, index=False)
    return result


def show_report(result):
    display_columns = [
        "StudentID", "Name", "Total", "Percentage", "Category"
    ]
    print("\nSTUDENT PERFORMANCE REPORT")
    print("=" * 72)
    print(result[display_columns].to_string(index=False))
    print("=" * 72)

    print("\nSUBJECT-WISE AVERAGES")
    subject_averages = result[SUBJECTS].mean().round(2)
    print(subject_averages.to_string())

    print("\nCATEGORY COUNTS")
    category_counts = result["Category"].value_counts()
    print(category_counts.to_string())

    print(f"\nFull report saved as: {REPORT_FILE}")
    print(f"Valid records analysed: {len(result)}")


def show_top_performers(result, count=3):
    print(f"\nTOP {min(count, len(result))} RESULTS")
    top = result.head(count)[["Name", "Total", "Percentage", "Category"]]
    print(top.to_string(index=False))


def create_charts(result):
    # Chart 1: average marks for each subject.
    averages = result[SUBJECTS].mean().sort_values(ascending=False)
    plt.figure(figsize=(9, 5))
    plt.bar(averages.index, averages.values)
    plt.title("Average Marks by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Average Marks (out of 100)")
    plt.ylim(0, 100)
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.savefig("subject_averages.png", dpi=160)
    plt.close()

    # Chart 2: number of students in each category.
    category_order = [
        "Excellent", "Very Good", "Good", "Needs Improvement", "Support Required"
    ]
    counts = result["Category"].value_counts().reindex(
        category_order, fill_value=0
    )
    plt.figure(figsize=(9, 5))
    plt.bar(counts.index, counts.values)
    plt.title("Student Count by Performance Band")
    plt.xlabel("Performance Band")
    plt.ylabel("Number of Students")
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.savefig("performance_bands.png", dpi=160)
    plt.close()

    print("Charts saved: subject_averages.png, performance_bands.png")


def main():
    try:
        students = load_and_validate(INPUT_FILE)
        report = analyse_students(students)
        show_report(report)
        show_top_performers(report)
        create_charts(report)
    except (FileNotFoundError, ValueError, PermissionError) as err:
        print("EXECUTION ERROR:", err)
    except (pd.errors.EmptyDataError, pd.errors.ParserError):
        print("DATA ERROR: The CSV file is empty or could not be parsed.")


if __name__ == "__main__":
    main()
