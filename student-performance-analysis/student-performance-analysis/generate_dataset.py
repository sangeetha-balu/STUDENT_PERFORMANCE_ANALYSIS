"""
generate_dataset.py
Generates a realistic synthetic student performance dataset for analysis.
Includes intentional messiness (missing values, duplicates) so the
cleaning step in analysis.py has real work to do.
"""
import numpy as np
import pandas as pd

np.random.seed(42)

n_students = 200
first_names = ["Ravi", "Priya", "Kumar", "Anu", "Vijay", "Divya", "Karthik", "Meena",
               "Suresh", "Lakshmi", "Arun", "Deepa", "Manoj", "Kavya", "Prakash", "Nisha"]
subjects = ["Math", "Science", "English", "Computer Science", "Social Studies"]

rows = []
for i in range(1, n_students + 1):
    name = np.random.choice(first_names) + f" {i}"
    subject = np.random.choice(subjects)
    study_hours = round(np.random.normal(5, 2), 1)
    study_hours = max(0.5, study_hours)
    attendance = np.random.randint(50, 101)

    # Marks loosely correlated with study hours and attendance, plus noise
    base_marks = 35 + (study_hours * 6) + (attendance * 0.25) + np.random.normal(0, 8)
    marks = int(np.clip(base_marks, 0, 100))

    rows.append({
        "student_id": i,
        "name": name,
        "subject": subject,
        "study_hours": study_hours,
        "attendance": attendance,
        "marks": marks
    })

df = pd.DataFrame(rows)

# Introduce some messiness: missing values
missing_indices = np.random.choice(df.index, size=15, replace=False)
df.loc[missing_indices, "marks"] = np.nan

missing_attendance = np.random.choice(df.index, size=10, replace=False)
df.loc[missing_attendance, "attendance"] = np.nan

# Introduce a few duplicate rows
duplicates = df.sample(5, random_state=1)
df = pd.concat([df, duplicates], ignore_index=True)

df.to_csv("data/student_performance.csv", index=False)
print(f"Generated dataset with {len(df)} rows -> data/student_performance.csv")
