
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Create dataset directly inside Python
data = {
    "Booking_ID": ["H01", "H02", "H03", "H04", "H05", "H06"],
    "Hotel_Type": ["Resort", "City", "Resort", "City", "Resort", "City"],
    "Lead_Time_days": [120, 7, 210, 45, 30, 90],
    "Nights": [4, 1, 5, 2, 3, 2],
    "Adults": [2, 1, 2, 2, 3, 1],
    "ADR_Rs": [6500, 3200, 7200, 4100, 5800, 3600],
    "Booking_Channel": [
        "OTA", "Direct", "OTA", "Corporate", "Direct", "OTA"
    ],
    "Cancelled": ["No", "No", "Yes", "No", "No", "Yes"]
}

df = pd.DataFrame(data)

print("HOTEL BOOKING DATASET")
print(df)


# ------------------------------------------------
# QUESTION 1: Histogram with KDE and Rug Plot
# ------------------------------------------------

plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x="Lead_Time_days",
    kde=True,
    color="skyblue",
    bins=6
)

sns.rugplot(
    data=df,
    x="Lead_Time_days",
    color="red",
    height=0.05
)

plt.xlabel("Lead Time (Days)")
plt.ylabel("Number of Bookings")
plt.title("Hotel Booking Lead Time Distribution")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()


# ------------------------------------------------
# QUESTION 2: Bookings by Channel and Cancellation
# ------------------------------------------------

plt.figure(figsize=(9, 5))

ax = sns.countplot(
    data=df,
    x="Booking_Channel",
    hue="Cancelled",
    order=["OTA", "Direct", "Corporate"]
)

# Calculate cancellation rate for each channel
rates = df.groupby("Booking_Channel")["Cancelled"].apply(
    lambda x: (x == "Yes").mean() * 100
)

# Add cancellation rate labels
for i, channel in enumerate(["OTA", "Direct", "Corporate"]):
    ax.text(
        i,
        3.25,
        f"Cancellation: {rates[channel]:.1f}%",
        ha="center",
        fontsize=9,
        color="darkred"
    )

plt.xlabel("Booking Channel")
plt.ylabel("Number of Bookings")
plt.title("Bookings by Channel and Cancellation Status")
plt.legend(title="Cancelled")
plt.tight_layout()
plt.show()

print("\nCancellation Rates:")
print(rates)


# ------------------------------------------------
# QUESTION 3: Notched Boxplot and Violin Plot
# ------------------------------------------------

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Notched boxplot
sns.boxplot(
    data=df,
    x="Hotel_Type",
    y="ADR_Rs",
    notch=True,
    ax=axes[0],
    color="lightblue"
)

axes[0].set_title("Notched Boxplot of ADR by Hotel Type")
axes[0].set_xlabel("Hotel Type")
axes[0].set_ylabel("ADR (Rs)")

# Violin plot
sns.violinplot(
    data=df,
    x="Hotel_Type",
    y="ADR_Rs",
    ax=axes[1],
    color="lightgreen",
    inner="quartile"
)

axes[1].set_title("Violin Plot of ADR by Hotel Type")
axes[1].set_xlabel("Hotel Type")
axes[1].set_ylabel("ADR (Rs)")

plt.tight_layout()
plt.show()


# ------------------------------------------------
# DISPLAY RESULTS
# ------------------------------------------------

print("\nAVERAGE ADR BY HOTEL TYPE")
print(df.groupby("Hotel_Type")["ADR_Rs"].mean())

print("\nBOOKING REVENUE")
df["Revenue_Rs"] = df["ADR_Rs"] * df["Nights"]
print(df[["Booking_ID", "Revenue_Rs"]])

print("\nTOTAL REVENUE BY BOOKING CHANNEL")
print(df.groupby("Booking_Channel")["Revenue_Rs"].sum())


# ------------------------------------------------
# SAVE DATASET FOR TABLEAU
# ------------------------------------------------

df.to_csv("Hotel_Bookings.csv", index=False)

print("\nCSV file created: Hotel_Bookings.csv")
