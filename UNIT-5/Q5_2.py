# Name: Vaibhav Sharma
# Roll Number (ERP): RU-25-11568
# Unit: 5
# Question Number: 5.2

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

FOLDER = Path(__file__).resolve().parent
SUBJECTS = ["Python", "Maths", "English", "Physics", "Statistics"]
GRADES = ["A", "B", "C", "D", "F"]
COLORS = ["#2563eb", "#16a34a", "#ea580c", "#9333ea", "#0891b2"]


def grade(percent):
    if percent >= 90:
        return "A"
    if percent >= 75:
        return "B"
    if percent >= 60:
        return "C"
    if percent >= 40:
        return "D"
    return "F"


def main():
    rng = np.random.default_rng(25)
    levels = np.array([94, 92, 89, 87, 84, 81, 79, 77, 74, 72, 70, 68,
                       65, 63, 60, 56, 53, 49, 44, 37, 32, 25])
    marks = np.clip(levels[:, None] + rng.integers(-8, 9, size=(len(levels), 5)), 0, 100)
    df = pd.DataFrame(marks, columns=SUBJECTS)
    df.insert(0, "Student", [f"Student {i:02d}" for i in range(1, len(df) + 1)])
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = df["Total"] / len(SUBJECTS)
    df["Grade"] = df["Percentage"].apply(grade)
    df.to_csv(FOLDER / "student_performance.csv", index=False)
    averages = df[SUBJECTS].mean()
    counts = df["Grade"].value_counts().reindex(GRADES, fill_value=0)
    print("Subject averages:\n", averages.round(2))
    print("\nGrade distribution:\n", counts)
    print("\nStudent performance:\n", df.to_string(index=False))

    plt.style.use("seaborn-v0_8-whitegrid")
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(averages.index, averages.values, color=COLORS,
                  label="Average marks", width=0.65)
    ax.bar_label(bars, fmt="%.1f", padding=4)
    ax.set(title="Average Marks by Subject", ylabel="Average marks (out of 100)", ylim=(0, 100))
    ax.grid(False, axis="x")
    ax.grid(axis="y", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(FOLDER / "bar_chart.png", dpi=300)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 6))
    nonzero = counts[counts > 0]
    largest = nonzero.idxmax()
    explode = [0.10 if label == largest else 0 for label in nonzero.index]
    wedges, _, percentages = ax.pie(nonzero.values, labels=nonzero.index, autopct="%1.1f%%",
                          explode=explode, startangle=90,
                          colors=[COLORS[GRADES.index(g)] for g in nonzero.index],
                          wedgeprops={"edgecolor": "white"})
    for label in percentages:
        label.set_color("white")
        label.set_fontweight("bold")
        label.set_fontsize(10)
    ax.set_title("Student Grade Distribution")
    ax.legend(wedges, [f"Grade {g} ({n} {'student' if n == 1 else 'students'})" for g, n in nonzero.items()],
              loc="lower center", bbox_to_anchor=(0.5, -0.11), ncol=2, fontsize=9)
    fig.tight_layout()
    fig.savefig(FOLDER / "pie_chart.png", dpi=300)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=range(0, 101, 10), color="#2563eb",
            edgecolor="white", label="Students")
    ax.axvline(df["Percentage"].mean(), color="#b91c1c", linestyle="--",
               label=f"Mean: {df['Percentage'].mean():.1f}%")
    ax.set(title="Distribution of Overall Student Percentages",
           xlabel="Percentage (%)", ylabel="Number of students", xlim=(0, 100))
    ax.grid(False, axis="x")
    ax.grid(axis="y", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(FOLDER / "histogram.png", dpi=300)
    plt.close(fig)

    print("\nThree charts saved at 300 DPI.")


if __name__ == "__main__":
    main()
