
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px

# Read CSV file
df = pd.read_csv("/content/Movie_Performance.csv")

# --------------------------------
# QUESTION 1: ROI DIVERGING BAR CHART
# --------------------------------

df["ROI"] = (
    (df["Box_Office_Cr"] - df["Budget_Cr"])
    / df["Budget_Cr"]
) * 100

avg_roi = df["ROI"].mean()

colors = [
    "green" if roi >= avg_roi else "red"
    for roi in df["ROI"]
]

plt.figure(figsize=(9, 5))

plt.barh(df["Movie_ID"], df["ROI"] - avg_roi, color=colors)

plt.axvline(0, color="black", linewidth=1)

plt.xlabel("ROI Difference from Average (%)")
plt.ylabel("Movie ID")
plt.title("Movie ROI Compared with Average ROI")

plt.tight_layout()
plt.show()

print("ROI Values:")
print(df[["Movie_ID", "ROI"]].round(2))
print("Average ROI:", round(avg_roi, 2), "%")

# --------------------------------
# QUESTION 2: LOG-LOG SCATTER PLOT
# --------------------------------

plt.figure(figsize=(8, 5))

plt.scatter(
    df["Budget_Cr"],
    df["Box_Office_Cr"],
    color="blue",
    s=100
)

# Add movie labels
for i in range(len(df)):
    plt.annotate(
        df["Movie_ID"][i],
        (df["Budget_Cr"][i], df["Box_Office_Cr"][i])
    )

# Break-even reference line
minimum = min(df["Budget_Cr"].min(), df["Box_Office_Cr"].min())
maximum = max(df["Budget_Cr"].max(), df["Box_Office_Cr"].max())

plt.plot(
    [minimum, maximum],
    [minimum, maximum],
    color="red",
    linestyle="--",
    label="Break-even line"
)

plt.xscale("log")
plt.yscale("log")

plt.xlabel("Budget (Crores)")
plt.ylabel("Box Office (Crores)")
plt.title("Movie Budget vs Box Office")
plt.legend()
plt.tight_layout()
plt.show()

# --------------------------------
# QUESTION 3: TREEMAP
# --------------------------------

fig = px.treemap(
    df,
    path=["Language", "Genre"],
    values="Box_Office_Cr",
    title="Movie Box Office Collection by Language and Genre"
)

fig.show()

# Language-wise collections
language_total = df.groupby("Language")["Box_Office_Cr"].sum()

print("Language-wise Box Office Collection:")
print(language_total.sort_values(ascending=False))
