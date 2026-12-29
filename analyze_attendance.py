import pandas as pd
import matplotlib.pyplot as plt

# 1. Load datasets
attendance = pd.read_csv("attendance_log.csv")
scores = pd.read_csv("exam_results.csv")

# 2. Calculate Attendance % and Average Score
attendance["Attendance_Pct"] = (
    attendance["Days_Present"] / attendance["Total_Days"] * 100
).round(2)

subject_cols = ["Math", "Physics", "English"]
scores["Avg_Score"] = scores[subject_cols].mean(axis=1).round(2)

# 3. Merge on Student_ID and Name
df = pd.merge(attendance, scores, on=["Student_ID", "Name"], how="inner")

# 4. Flag At-Risk Students (Attendance < 75% OR Avg_Score < 60%)
def classify_risk(row):
    if row["Attendance_Pct"] < 75 or row["Avg_Score"] < 60:
        return "At Risk"
    elif row["Attendance_Pct"] < 85 or row["Avg_Score"] < 70:
        return "Watchlist"
    return "On Track"

df["Risk_Status"] = df.apply(classify_risk, axis=1)

# 5. Summary metrics: Correlation & Section Groupby
corr = df["Attendance_Pct"].corr(df["Avg_Score"])
print(f"Pearson Correlation (Attendance % vs Avg Score): {corr:.3f}\n")

section_summary = (
    df.groupby("Section")[["Attendance_Pct", "Avg_Score"]]
    .mean()
    .round(2)
)
print("Section Averages:")
print(section_summary, "\n")

at_risk = df[df["Risk_Status"] == "At Risk"]
print(f"At-Risk Students Identified: {len(at_risk)}")
print(at_risk[["Student_ID", "Name", "Section", "Attendance_Pct", "Avg_Score"]])

# 6. Export reports
df.sort_values("Avg_Score", ascending=True).to_csv(
    "attendance_performance_report.csv", index=False
)
section_summary.to_csv("section_summary.csv")
print("\nSaved 'attendance_performance_report.csv' and 'section_summary.csv'")

# 7. Scatter plot with trendline
plt.figure(figsize=(8, 5))
colors = {"On Track": "#2ca02c", "Watchlist": "#ff7f0e", "At Risk": "#d62728"}

for status, group in df.groupby("Risk_Status"):
    plt.scatter(
        group["Attendance_Pct"],
        group["Avg_Score"],
        label=status,
        color=colors[status],
        s=90,
        alpha=0.85,
    )

# Linear regression trendline (NumPy via pandas values)
x = df["Attendance_Pct"]
y = df["Avg_Score"]
slope = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum()
intercept = y.mean() - slope * x.mean()
plt.plot(x.sort_values(), slope * x.sort_values() + intercept, linestyle="--", color="steelblue", label=f"Trendline (r = {corr:.2f})")

plt.title("Attendance Rate vs. Average Exam Score")
plt.xlabel("Attendance (%)")
plt.ylabel("Average Score (%)")
plt.legend()
plt.grid(True, linestyle=":", alpha=0.6)
plt.tight_layout()
plt.savefig("attendance_vs_score.png", dpi=150)
print("Saved 'attendance_vs_score.png'")
