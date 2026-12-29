
# SET 13: E-COMMERCE PRODUCT RETURNS ANALYSIS

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

from statsmodels.graphics.mosaicplot import mosaic

# --------------------------------------------------
# DATASET
# --------------------------------------------------

data = {
    "Order_ID": ["R01", "R02", "R03", "R04", "R05", "R06"],
    "Category": [
        "Fashion", "Electronics", "Fashion",
        "Home", "Electronics", "Beauty"
    ],
    "Price_Rs": [1299, 18999, 899, 2499, 7499, 599],
    "Discount_pct": [40, 10, 50, 20, 15, 30],
    "Delivery_Days": [5, 3, 6, 4, 7, 2],
    "Returned": ["Yes", "No", "Yes", "No", "Yes", "No"],
    "Return_Reason": [
        "Size Issue", "None", "Quality",
        "None", "Damaged", "None"
    ],
    "Customer_Rating": [2, 5, 1, 4, 2, 4]
}

df = pd.DataFrame(data)

print("E-COMMERCE RETURNS DATASET")
print(df)

# --------------------------------------------------
# QUESTION 1: MOSAIC PLOT
# --------------------------------------------------

plt.figure(figsize=(9, 6))

mosaic(
    df,
    ["Category", "Returned"],
    title="Mosaic Plot: Category vs Returned"
)

plt.show()

# --------------------------------------------------
# QUESTION 2: BOXPLOT WITH STRIPPLOT
# --------------------------------------------------

plt.figure(figsize=(8, 6))

sns.boxplot(
    data=df,
    x="Returned",
    y="Discount_pct",
    color="lightblue"
)

sns.stripplot(
    data=df,
    x="Returned",
    y="Discount_pct",
    color="red",
    size=9,
    jitter=True
)

plt.title("Discount Percentage by Return Status")
plt.xlabel("Returned")
plt.ylabel("Discount Percentage")
plt.grid(axis="y", alpha=0.3)

plt.show()

print("\nAverage Discount by Return Status:")
print(df.groupby("Returned")["Discount_pct"].mean())

# --------------------------------------------------
# QUESTION 3: PARALLEL CATEGORIES DIAGRAM
# --------------------------------------------------

fig = px.parallel_categories(
    df,
    dimensions=[
        "Category",
        "Returned",
        "Return_Reason"
    ],
    color="Customer_Rating",
    color_continuous_scale=px.colors.sequential.Teal,
    title="Product Category to Return Reason Analysis"
)

fig.show()

# Display returned orders
returned_orders = df[df["Returned"] == "Yes"]

print("\nRETURNED ORDERS:")
print(
    returned_orders[
        ["Order_ID", "Category", "Returned", "Return_Reason"]
    ]
)

print("\nReturn Count by Category:")
print(returned_orders["Category"].value_counts())
