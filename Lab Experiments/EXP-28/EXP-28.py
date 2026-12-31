
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Create dataset
data = {
    "Job_ID": ["J01", "J02", "J03", "J04", "J05", "J06"],
    "Role": [
        "Data Analyst", "ML Engineer", "Data Engineer",
        "GenAI Engineer", "BI Developer", "Data Scientist"
    ],
    "Skill": ["SQL", "Python", "Spark", "LLMs", "Tableau", "R"],
    "City": [
        "Bengaluru", "Hyderabad", "Pune",
        "Bengaluru", "Chennai", "Mumbai"
    ],
    "Experience_yrs": [2, 4, 5, 3, 3, 6],
    "Salary_LPA": [8, 22, 20, 30, 11, 26],
    "Work_Mode": [
        "Hybrid", "Remote", "Hybrid",
        "Remote", "On-site", "Hybrid"
    ],
    "Applicants": [340, 520, 210, 880, 150, 300]
}

df = pd.DataFrame(data)

print("TECH JOB MARKET DATASET")
print(df)

# ------------------------------------------------
# QUESTION 1: Horizontal bar chart of Salary by Role
# ------------------------------------------------

plt.figure(figsize=(10, 6))

colors = [
    "crimson" if role == "GenAI Engineer" else "grey"
    for role in df["Role"]
]

plt.barh(df["Role"], df["Salary_LPA"], color=colors)

plt.xlabel("Salary (LPA)")
plt.ylabel("Job Role")
plt.title("Salary Comparison by Tech Job Role")
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()


# ------------------------------------------------
# QUESTION 2: Experience vs Salary
# Bubble size represents Applicants
# ------------------------------------------------

plt.figure(figsize=(10, 6))

plt.scatter(
    df["Experience_yrs"],
    df["Salary_LPA"],
    s=df["Applicants"] * 0.5,
    alpha=0.6,
    color="teal",
    edgecolor="black"
)

for i in range(len(df)):
    plt.annotate(
        df["Role"][i],
        (df["Experience_yrs"][i], df["Salary_LPA"][i]),
        xytext=(5, 7),
        textcoords="offset points",
        fontsize=8
    )

plt.xlabel("Experience (Years)")
plt.ylabel("Salary (LPA)")
plt.title("Experience vs Salary with Applicant Size")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()


# ------------------------------------------------
# QUESTION 3: Work Mode Pie Chart and Bar Chart
# ------------------------------------------------

work_counts = df["Work_Mode"].value_counts()

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Pie chart
axes[0].pie(
    work_counts,
    labels=work_counts.index,
    autopct="%1.1f%%",
    startangle=90
)
axes[0].set_title("Work Mode Distribution - Pie Chart")

# Bar chart
axes[1].bar(
    work_counts.index,
    work_counts.values,
    color=["skyblue", "orange", "green"]
)
axes[1].set_title("Work Mode Distribution - Bar Chart")
axes[1].set_xlabel("Work Mode")
axes[1].set_ylabel("Number of Job Postings")

plt.tight_layout()
plt.show()


# ------------------------------------------------
# Display observations
# ------------------------------------------------

print("\nOBSERVATIONS")

print("Highest Salary:")
print(df.loc[df["Salary_LPA"].idxmax(), ["Role", "Salary_LPA"]])

print("\nHighest Applicants:")
print(df.loc[df["Applicants"].idxmax(), ["Role", "Applicants"]])

print("\nAverage Salary by Work Mode:")
print(df.groupby("Work_Mode")["Salary_LPA"].mean())

print("\nWork Mode Counts:")
print(work_counts)
