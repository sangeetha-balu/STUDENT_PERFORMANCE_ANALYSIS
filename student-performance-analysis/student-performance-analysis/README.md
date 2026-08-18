# Student Performance Analysis

An end-to-end data analysis project using **NumPy**, **pandas**, and **Matplotlib** — from raw, messy data to a cleaned dataset, statistical exploration, and visualized insights.

## Project Overview

This project analyzes a dataset of 200+ students across 5 subjects, examining how study hours and attendance relate to academic performance. It demonstrates a complete data analysis workflow: **load → clean → explore → visualize → report**.

## Dataset

`data/student_performance.csv` contains:
- `student_id`, `name`, `subject`
- `study_hours` — average daily study hours
- `attendance` — attendance percentage
- `marks` — exam marks (target variable)

The raw dataset intentionally includes **missing values** and **duplicate rows** to simulate a real-world messy dataset that requires cleaning.

`generate_dataset.py` creates this synthetic dataset (with a fixed random seed for reproducibility).

## What the analysis does

1. **Load** — reads the CSV into a pandas DataFrame
2. **Clean** — removes duplicate student records, fills missing `marks`/`attendance` values with column means
3. **Explore** — summary statistics, average marks by subject, correlation analysis, top performers
4. **Visualize** — generates 5 charts saved to `charts/`
5. **Report** — prints a summary of key findings to the console

## Charts generated

| Chart | Shows |
|-------|-------|
| `avg_marks_by_subject.png` | Which subjects students score highest/lowest in |
| `study_hours_vs_marks.png` | Relationship between study hours and marks |
| `attendance_vs_marks.png` | Relationship between attendance and marks |
| `marks_distribution.png` | Overall distribution of marks (histogram) |
| `correlation_heatmap.png` | Correlation matrix between study hours, attendance, and marks |

## Key findings (from this dataset)

- Overall average marks: **~82**
- **Study hours show a strong positive correlation (0.75)** with marks — the single biggest factor in this dataset
- Attendance shows a **weaker correlation (0.21)** with marks
- Social Studies and English had the highest average marks; Science was the weakest subject

## How to run

```bash
pip install numpy pandas matplotlib
python generate_dataset.py   # generates data/student_performance.csv
python analysis.py           # runs cleaning, analysis, and generates charts
```

## Skills demonstrated

- Data cleaning (missing values, duplicates) with pandas
- Exploratory data analysis (groupby, correlation, describe)
- Data visualization with Matplotlib (bar, scatter, histogram, heatmap)
- Structuring a reproducible, end-to-end analysis pipeline

## About

Built by Sangeetha B, Software Trainer at CADD Centre, Mayiladuthurai — as part of a portfolio combining Python teaching expertise with applied data analysis skills.
