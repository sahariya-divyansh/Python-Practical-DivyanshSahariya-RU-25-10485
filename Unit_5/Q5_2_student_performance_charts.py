# Name    : Divyansh Sahariya
# Roll No : RU-25-10485
# Unit    : 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.2 - Multi-Chart Student Performance Report

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]


def build_dataframe():
    names = ["Aarav", "Isha", "Rohan", "Sneha", "Vikram", "Ananya", "Kabir", "Meera",
             "Arjun", "Pooja", "Nikhil", "Tanvi", "Rahul", "Simran", "Dev", "Kavya",
             "Yash", "Riya", "Harsh", "Nisha", "Aditya", "Sakshi"]
    rng = np.random.default_rng(10485)          # roll number as seed so results stay same
    # each student has a "level", marks are spread around it
    level = rng.normal(68, 12, len(names))
    data = {"Name": names}
    difficulty = {"Maths": -6, "Physics": -3, "Chemistry": 0, "English": 5, "Computer": 4}
    for sub in SUBJECTS:
        marks = level + difficulty[sub] + rng.normal(0, 8, len(names))
        data[sub] = np.clip(marks, 20, 100).round().astype(int)
    return pd.DataFrame(data)


def grade(p):
    if p >= 85:
        return "A"
    elif p >= 70:
        return "B"
    elif p >= 55:
        return "C"
    elif p >= 40:
        return "D"
    return "F"


def main():
    df = build_dataframe()
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = (df["Total"] / (len(SUBJECTS) * 100) * 100).round(2)
    df["Grade"] = df["Percentage"].apply(grade)
    df = df.sort_values("Percentage", ascending=False).reset_index(drop=True)
    df.index = df.index + 1

    print("Student marks:\n")
    print(df.to_string())

    sub_avg = df[SUBJECTS].mean().round(2)
    print("\nSubject averages:\n", sub_avg.to_string())
    grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
    grade_counts = grade_counts[grade_counts > 0]
    print("\nGrade distribution:\n", grade_counts.to_string())

    df.to_csv(os.path.join(BASE, "student_marks.csv"), index_label="Rank")

    plt.style.use("seaborn-v0_8-whitegrid")

    # ---------- (a) bar chart ----------
    fig, ax = plt.subplots(figsize=(9, 5.5))
    colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd"]
    bars = ax.bar(SUBJECTS, sub_avg.values, color=colors, edgecolor="black", width=0.6)
    for bar, sub in zip(bars, SUBJECTS):
        bar.set_label(sub)
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
                f"{bar.get_height():.1f}", ha="center", fontweight="bold")
    ax.axhline(sub_avg.mean(), color="gray", linestyle="--", label=f"Overall avg ({sub_avg.mean():.1f})")
    ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
    ax.set_xlabel("Subject")
    ax.set_ylabel("Average Marks (out of 100)")
    ax.set_ylim(0, 110)
    ax.legend(loc="upper left", fontsize=9, ncol=3, frameon=True)
    ax.grid(axis="y", alpha=0.6)
    fig.tight_layout()
    fig.savefig(os.path.join(BASE, "bar_subject_average.png"), dpi=300)
    plt.close(fig)

    # ---------- (b) pie chart ----------
    fig, ax = plt.subplots(figsize=(7, 7))
    explode = [0.1 if i == 0 else 0 for i in range(len(grade_counts))]   # pull out the top grade slice
    pie_colors = {"A": "#2ecc71", "B": "#3498db", "C": "#f1c40f", "D": "#e67e22", "F": "#e74c3c"}
    wedges, texts, autotexts = ax.pie(
        grade_counts.values, labels=[f"Grade {g}" for g in grade_counts.index],
        autopct="%1.1f%%", startangle=90, explode=explode,
        colors=[pie_colors[g] for g in grade_counts.index],
        wedgeprops={"edgecolor": "white"})
    for t in autotexts:
        t.set_color("white")
        t.set_fontweight("bold")
    ax.set_title("Grade Distribution of Students", fontsize=14, fontweight="bold")
    ax.legend(wedges, [f"{g}: {c} student{'s' if c > 1 else ''}" for g, c in grade_counts.items()],
              title="Grades", loc="lower left", bbox_to_anchor=(-0.1, -0.05))
    fig.tight_layout()
    fig.savefig(os.path.join(BASE, "pie_grade_distribution.png"), dpi=300)
    plt.close(fig)

    # ---------- (c) histogram ----------
    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.hist(df["Percentage"], bins=range(30, 101, 5), color="#5dade2", edgecolor="black",
            alpha=0.85, label="No. of students")
    mean_p = df["Percentage"].mean()
    ax.axvline(mean_p, color="red", linestyle="--", linewidth=2, label=f"Mean = {mean_p:.1f}%")
    ax.axvline(df["Percentage"].median(), color="green", linestyle=":", linewidth=2,
               label=f"Median = {df['Percentage'].median():.1f}%")
    ax.set_title("Distribution of Overall Percentage", fontsize=14, fontweight="bold")
    ax.set_xlabel("Percentage")
    ax.set_ylabel("Number of Students")
    ax.set_xticks(range(30, 101, 5))
    ax.legend()
    ax.grid(alpha=0.6)
    fig.tight_layout()
    fig.savefig(os.path.join(BASE, "histogram_percentage.png"), dpi=300)
    plt.close(fig)

    print("\nSaved charts: bar_subject_average.png, pie_grade_distribution.png, histogram_percentage.png")


if __name__ == "__main__":
    main()
