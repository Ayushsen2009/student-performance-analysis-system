# Student Performance Analysis System

A Python and MySQL data-analysis project built for **Class XII CBSE Informatics Practices (2026–27)**. The system validates student marks from CSV data, computes totals, percentages, and performance bands, exports sorted merit reports, verifies results using equivalent MySQL queries, and generates high-resolution Matplotlib charts.

---

## Features

- **Automated Data Validation:** Checks for missing required columns, blank IDs/names, non-numeric or out-of-range marks (`0–100`), and duplicate `StudentID` entries. Flagged records are logged automatically to `validation_issues.csv`.
- **Merit & Band Classification:** Calculates student totals (out of 500), percentages (rounded to 2 decimal places), and assigns a performance band, sorting students by merit (`Percentage` descending, then `Name` ascending).
- **Console & CSV Reporting:** Prints formatted student summaries, subject-wise averages, category counts, and top performers, while exporting the full table to `performance_report.csv`.
- **Visual Analytics:** Generates two 160 DPI Matplotlib bar charts (`subject_averages.png` and `performance_bands.png`).
- **MySQL 8.0 Verification:** Includes a complete SQL script (`database_setup.sql`) to create the `school_analytics.students` table and cross-verify merit rankings.

---

## Repository Structure

```text
student-performance-analysis-system/
├── assets/
│   ├── subject_averages.png      # Sample chart: average marks by subject
│   └── performance_bands.png     # Sample chart: student count by performance band
├── student_performance.py        # Main Python program (validation, analysis, charts)
├── students.csv                  # Input dataset (10 sample student records)
├── performance_report.csv        # Sample generated merit report
├── database_setup.sql            # MySQL 8.0 schema, seed data & merit queries
├── requirements.txt              # Python package dependencies
├── .gitignore                    # Git ignore rules
├── LICENSE                       # MIT License
└── README.md                     # Project documentation
```

---

## Performance Band Criteria

| Percentage Range | Performance Band |
| :--- | :--- |
| `>= 90%` | Excellent |
| `75% – 89.99%` | Very Good |
| `60% – 74.99%` | Good |
| `40% – 59.99%` | Needs Improvement |
| `< 40%` | Support Required |

---

## Getting Started

### Prerequisites

- Python **3.11+**
- MySQL **8.0+** (optional, for running SQL verification queries)

### 1. Clone the Repository & Install Dependencies

```bash
git clone https://github.com/<your-username>/student-performance-analysis-system.git
cd student-performance-analysis-system
pip install -r requirements.txt
```

### 2. Run the Python Analysis Program

```bash
python student_performance.py
```

The script reads `students.csv`, validates all records, displays the report in the console, and writes:
- `performance_report.csv`
- `subject_averages.png`
- `performance_bands.png`
- `validation_issues.csv` *(only created if invalid or duplicate rows are detected)*

### 3. Run the MySQL Verification Script (Optional)

```bash
mysql -u root -p < database_setup.sql
```

---

## Sample Output

### Console Merit Report

```text
Validation complete: no issues found.

STUDENT PERFORMANCE REPORT
========================================================================
StudentID    Name  Total  Percentage  Category
     S006    Sana    476        95.2 Excellent
     S004   Meera    459        91.8 Excellent
     S002    Diya    457        91.4 Excellent
     S008   Anaya    423        84.6 Very Good
     S001   Aarav    419        83.8 Very Good
     S010    Myra    412        82.4 Very Good
     S007 Reyansh    391        78.2 Very Good
     S003   Kabir    368        73.6      Good
     S009  Vihaan    352        70.4      Good
     S005  Ishaan    301        60.2      Good
========================================================================

TOP 3 RESULTS
 Name  Total  Percentage  Category
 Sana    476        95.2 Excellent
Meera    459        91.8 Excellent
 Diya    457        91.4 Excellent
```

### Generated Charts

![Average Marks by Subject](https://raw.githubusercontent.com/ayushsen2009/student-performance-analysis-system/main/assets/subject_averages.png
)

![Student Count by Performance Band](https://raw.githubusercontent.com/ayushsen2009/student-performance-analysis-system/main/assets/performance_bands.png
)

---

## Project Team

Class XII CBSE Informatics Practices (2026–27):

- **Farhan Hashmi** — Group Leader
- **Shivraj Agarwal**
- **Shivam Kumar**
- **Ayush Sen**
- **Anshuman**

---

## License

This project is licensed under the [MIT License](LICENSE).
