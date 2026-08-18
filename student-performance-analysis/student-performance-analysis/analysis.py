"""
analysis.py
End-to-end analysis of student performance data:
1. Load data
2. Clean data (handle missing values, remove duplicates)
3. Explore data (summary statistics, correlations)
4. Visualize findings (saved as PNG charts in charts/)
5. Print a summary report
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# 1. Load data
# ---------------------------------------------------------
df = pd.read_csv("data/student_performance.csv")
print(f"Loaded {len(df)} rows, {df.shape[1]} columns")
print(df.head())

# ---------------------------------------------------------
# 2. Clean data
# ---------------------------------------------------------
print("\n--- Cleaning ---")

# Check for duplicates
duplicate_count = df.duplicated(subset=["student_id"]).sum()
print(f"Duplicate rows found: {duplicate_count}")
df = df.drop_duplicates(subset=["student_id"])

# Check for missing values
print("\nMissing values per column:")
print(df.isnull().sum())

# Fill missing marks and attendance with column mean (rounded)
df["marks"] = df["marks"].fillna(round(df["marks"].mean()))
df["attendance"] = df["attendance"].fillna(round(df["attendance"].mean()))

print(f"\nRows after cleaning: {len(df)}")

# ---------------------------------------------------------
# 3. Explore data
# ---------------------------------------------------------
print("\n--- Summary Statistics ---")
print(df[["study_hours", "attendance", "marks"]].describe())

print("\n--- Average marks by subject ---")
avg_by_subject = df.groupby("subject")["marks"].mean().sort_values(ascending=False)
print(avg_by_subject)

print("\n--- Correlation between study hours, attendance, and marks ---")
correlation = df[["study_hours", "attendance", "marks"]].corr()
print(correlation)

top_5 = df.sort_values("marks", ascending=False).head(5)
print("\n--- Top 5 performing students ---")
print(top_5[["name", "subject", "marks"]])

# ---------------------------------------------------------
# 4. Visualizations
# ---------------------------------------------------------

# Chart 1: Average marks by subject
plt.figure(figsize=(8, 5))
avg_by_subject.plot(kind="bar", color="#4C72B0")
plt.title("Average Marks by Subject")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("charts/avg_marks_by_subject.png")
plt.close()

# Chart 2: Study hours vs marks (scatter)
plt.figure(figsize=(8, 5))
plt.scatter(df["study_hours"], df["marks"], alpha=0.6, color="#55A868")
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours per Day")
plt.ylabel("Marks")
plt.tight_layout()
plt.savefig("charts/study_hours_vs_marks.png")
plt.close()

# Chart 3: Attendance vs marks (scatter)
plt.figure(figsize=(8, 5))
plt.scatter(df["attendance"], df["marks"], alpha=0.6, color="#C44E52")
plt.title("Attendance vs Marks")
plt.xlabel("Attendance (%)")
plt.ylabel("Marks")
plt.tight_layout()
plt.savefig("charts/attendance_vs_marks.png")
plt.close()

# Chart 4: Distribution of marks (histogram)
plt.figure(figsize=(8, 5))
plt.hist(df["marks"], bins=15, color="#8172B2", edgecolor="black")
plt.title("Distribution of Marks")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig("charts/marks_distribution.png")
plt.close()

# Chart 5: Correlation heatmap (using matplotlib only, no seaborn)
plt.figure(figsize=(6, 5))
plt.imshow(correlation, cmap="coolwarm", vmin=-1, vmax=1)
plt.colorbar(label="Correlation")
plt.xticks(range(len(correlation.columns)), correlation.columns, rotation=30)
plt.yticks(range(len(correlation.columns)), correlation.columns)
for i in range(len(correlation.columns)):
    for j in range(len(correlation.columns)):
        plt.text(j, i, f"{correlation.iloc[i, j]:.2f}", ha="center", va="center", color="black")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("charts/correlation_heatmap.png")
plt.close()

print("\nAll charts saved to charts/ folder.")

# ---------------------------------------------------------
# 5. Summary report
# ---------------------------------------------------------
print("\n=== SUMMARY REPORT ===")
print(f"Total students analyzed: {len(df)}")
print(f"Overall average marks: {df['marks'].mean():.2f}")
print(f"Best performing subject: {avg_by_subject.idxmax()} ({avg_by_subject.max():.2f} avg marks)")
print(f"Weakest subject: {avg_by_subject.idxmin()} ({avg_by_subject.min():.2f} avg marks)")
print(f"Correlation between study hours and marks: {correlation.loc['study_hours', 'marks']:.2f}")
print(f"Correlation between attendance and marks: {correlation.loc['attendance', 'marks']:.2f}")
