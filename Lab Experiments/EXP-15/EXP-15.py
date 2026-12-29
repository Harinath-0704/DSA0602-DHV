
# SET 15: SOCIAL MEDIA INFLUENCER CAMPAIGN ANALYSIS

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# --------------------------------------------------
# DATASET
# --------------------------------------------------

data = {
    "Post_ID": ["P01", "P02", "P03", "P04", "P05", "P06"],
    "Platform": [
        "Instagram", "YouTube", "Instagram",
        "X", "YouTube", "LinkedIn"
    ],
    "Content_Type": [
        "Reel", "Video", "Carousel",
        "Thread", "Short", "Article"
    ],
    "Followers_K": [250, 820, 250, 120, 820, 60],
    "Likes": [18500, 42000, 9200, 3100, 26500, 2400],
    "Comments": [640, 2100, 310, 420, 980, 180],
    "Shares": [1200, 3500, 450, 900, 2200, 260],
    "Post_Date": [
        "2025-06-02", "2025-06-05", "2025-06-09",
        "2025-06-12", "2025-06-16", "2025-06-20"
    ]
}

df = pd.DataFrame(data)

print("INFLUENCER CAMPAIGN DATASET")
print(df)

# --------------------------------------------------
# QUESTION 1: ENGAGEMENT RATE AND DOT PLOT
# --------------------------------------------------

df["Engagement_Rate"] = (
    (df["Likes"] + df["Comments"] + df["Shares"])
    / (df["Followers_K"] * 1000)
) * 100

sorted_df = df.sort_values(
    "Engagement_Rate",
    ascending=False
)

print("\nENGAGEMENT RATE:")
print(
    sorted_df[
        ["Post_ID", "Platform", "Content_Type", "Engagement_Rate"]
    ].to_string(index=False)
)

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=sorted_df,
    x="Engagement_Rate",
    y="Post_ID",
    hue="Platform",
    s=150
)

plt.title("Engagement Rate by Post")
plt.xlabel("Engagement Rate (%)")
plt.ylabel("Post ID")
plt.grid(axis="x", alpha=0.3)
plt.show()

# --------------------------------------------------
# QUESTION 2: 100% STACKED BAR CHART
# --------------------------------------------------

platform_data = df.groupby("Platform")[
    ["Likes", "Comments", "Shares"]
].sum()

# Convert values into percentages
platform_percent = platform_data.div(
    platform_data.sum(axis=1),
    axis=0
) * 100

print("\nPLATFORM INTERACTION PERCENTAGES:")
print(platform_percent.round(2))

platform_percent.plot(
    kind="bar",
    stacked=True,
    figsize=(10, 6),
    color=["skyblue", "orange", "green"]
)

plt.title("100% Stacked Bar Chart of Platform Interactions")
plt.xlabel("Platform")
plt.ylabel("Percentage (%)")
plt.legend(title="Interaction Type")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# --------------------------------------------------
# QUESTION 3: BUBBLE CHART
# --------------------------------------------------

fig = px.scatter(
    df,
    x="Followers_K",
    y="Likes",
    size="Shares",
    color="Platform",
    hover_name="Post_ID",
    log_x=True,
    title="Followers vs Likes by Social Media Platform",
    labels={
        "Followers_K": "Followers (Thousands)",
        "Likes": "Number of Likes",
        "Shares": "Number of Shares"
    }
)

fig.show()

print("\nCAMPAIGN ANALYSIS COMPLETED")
