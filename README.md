# Automated Attendance & Performance Correlation Tracker (Python, Pandas & Matplotlib)

An end-to-end academic analytics pipeline that merges attendance logs with exam scores, computes Pearson correlation, groups metrics by section, flags at-risk students, and plots a regression trendline.

## What This Project Does
- Loads and merges `attendance_log.csv` and `exam_results.csv` on `Student_ID` and `Name`.
- Calculates student `Attendance_Pct` and overall `Avg_Score` across Math, Physics, and English.
- Classifies students into `At Risk` (`Attendance < 75%` or `Avg_Score < 60%`), `Watchlist`, or `On Track`.
- Computes the **Pearson correlation (`r`)** between attendance rate and average exam score.
- Aggregates average attendance and exam performance by `Section` using `groupby()`.
- Exports `attendance_performance_report.csv`, `section_summary.csv`, and generates a scatter plot with a linear trendline (`attendance_vs_score.png`).

## Key Visual
![Attendance Rate vs. Average Exam Score](attendance_vs_score.png)

## Project Files
- `analyze_attendance.py` — Data merging, correlation analysis, risk classification, CSV exports, and scatter plot script
- `attendance_log.csv` — Sample student attendance log (`Days_Present` / `Total_Days`)
- `exam_results.csv` — Sample subject exam scores
- `attendance_performance_report.csv` — Merged student-level report sorted by average score
- `section_summary.csv` — Section-level mean attendance and exam scores
- `attendance_vs_score.png` — Scatter plot with risk-status color coding and linear trendline

## How to Run
1. Open the project folder in VS Code and open the integrated terminal (`Ctrl + ~` or **Terminal → New Terminal**).
2. Install dependencies (if not already installed):
   ```bash
   pip install pandas matplotlib
