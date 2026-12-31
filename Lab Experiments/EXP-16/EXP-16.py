
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Create dataset directly inside Python
data = {
    "Flight_ID": ["F01", "F02", "F03", "F04", "F05", "F06"],
    "Airline": [
        "Airline_A", "Airline_B", "Airline_A",
        "Airline_C", "Airline_B", "Airline_C"
    ],
    "Origin": ["BLR", "DEL", "MAA", "BOM", "HYD", "CCU"],
    "Destination": ["DEL", "BOM", "CCU", "BLR", "DEL", "MAA"],
    "Sched_Dep_Hour": [6, 18, 9, 21, 14, 19],
    "Dep_Delay_min": [5, 42, 15, 65, 0, 28],
    "Arr_Delay_min": [2, 35, 10, 58, -6, 22],
    "Delay_Cause": [
        "None", "Weather", "ATC",
        "Technical", "None", "Late Aircraft"
    ]
}

df = pd.DataFrame(data)

print("FLIGHT DELAY DATASET")
print(df)


# ------------------------------------------------
# QUESTION 1: Departure Delay vs Arrival Delay
# ------------------------------------------------

plt.figure(figsize=(8, 6))

plt.scatter(
    df["Dep_Delay_min"],
    df["Arr_Delay_min"],
    color="blue",
    s=100,
    edgecolor="black"
)

# Reference line y = x
ax = plt.gca()
ax.axline((0, 0), slope=1, color="red",
          linestyle="--", label="y = x reference line")

for i in range(len(df)):
    plt.annotate(
        df["Flight_ID"][i],
        (df["Dep_Delay_min"][i], df["Arr_Delay_min"][i]),
        xytext=(5, 5),
        textcoords="offset points"
    )

plt.xlabel("Departure Delay (minutes)")
plt.ylabel("Arrival Delay (minutes)")
plt.title("Departure Delay vs Arrival Delay")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()


# ------------------------------------------------
# QUESTION 2: ECDF of Arrival Delay
# ------------------------------------------------

plt.figure(figsize=(8, 5))

sns.ecdfplot(
    data=df,
    x="Arr_Delay_min",
    color="green",
    linewidth=2
)

# Vertical reference line at 15 minutes
plt.axvline(
    x=15,
    color="red",
    linestyle="--",
    label="15-minute delay"
)

plt.xlabel("Arrival Delay (minutes)")
plt.ylabel("Cumulative Proportion")
plt.title("ECDF of Flight Arrival Delays")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

# Percentage of flights arriving within 15 minutes
on_time = (df["Arr_Delay_min"] <= 15).mean() * 100

print("Flights arriving within 15 minutes:", on_time, "%")


# ------------------------------------------------
# QUESTION 3: Mean and Standard Error by Airline
# ------------------------------------------------

summary = df.groupby("Airline")["Arr_Delay_min"].agg(
    Mean="mean",
    Std="std",
    Count="count"
)

summary["SE"] = summary["Std"] / np.sqrt(summary["Count"])

print("\nAIRLINE DELAY SUMMARY")
print(summary)

plt.figure(figsize=(8, 5))

plt.errorbar(
    summary.index,
    summary["Mean"],
    yerr=summary["SE"],
    fmt="o",
    markersize=8,
    capsize=5,
    color="blue",
    ecolor="black"
)

plt.axhline(0, color="grey", linestyle="--")
plt.xlabel("Airline")
plt.ylabel("Mean Arrival Delay (minutes)")
plt.title("Mean Arrival Delay by Airline with Standard Error")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()


# ------------------------------------------------
# SAVE DATASET FOR TABLEAU
# ------------------------------------------------

df.to_csv("Flight_Delay_Records.csv", index=False)

print("\nCSV file created: Flight_Delay_Records.csv")
