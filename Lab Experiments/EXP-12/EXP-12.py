
# SET 12: MUSIC STREAMING AUDIO FEATURES ANALYSIS

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# --------------------------------------------------
# DATASET
# --------------------------------------------------

data = {
    "Track_ID": ["S01", "S02", "S03", "S04", "S05", "S06"],
    "Genre": ["Pop", "Hip-Hop", "Rock", "Classical", "EDM", "Indie"],
    "Tempo_BPM": [118, 92, 140, 70, 128, 105],
    "Energy": [0.72, 0.68, 0.88, 0.20, 0.92, 0.45],
    "Danceability": [0.80, 0.85, 0.52, 0.25, 0.75, 0.60],
    "Valence": [0.65, 0.48, 0.40, 0.30, 0.58, 0.70],
    "Duration_sec": [205, 180, 245, 320, 210, 230],
    "Streams_Mn": [320, 410, 150, 25, 280, 90]
}

df = pd.DataFrame(data)

print("MUSIC STREAMING DATASET")
print(df)

# --------------------------------------------------
# QUESTION 1: STANDARD SCALING AND PCA BIPLOT
# --------------------------------------------------

features = [
    "Tempo_BPM",
    "Energy",
    "Danceability",
    "Valence",
    "Duration_sec"
]

# Standardize the features
scaler = StandardScaler()
scaled_data = scaler.fit_transform(df[features])

# Apply PCA
pca = PCA(n_components=2)
pca_scores = pca.fit_transform(scaled_data)

# PCA scores
plt.figure(figsize=(9, 6))

plt.scatter(
    pca_scores[:, 0],
    pca_scores[:, 1],
    color="blue",
    s=100
)

for i, track in enumerate(df["Track_ID"]):
    plt.text(
        pca_scores[i, 0] + 0.05,
        pca_scores[i, 1] + 0.05,
        track
    )

# Draw loading arrows
loadings = pca.components_.T

for i, feature in enumerate(features):
    plt.arrow(
        0, 0,
        loadings[i, 0] * 2,
        loadings[i, 1] * 2,
        color="red",
        head_width=0.08
    )

    plt.text(
        loadings[i, 0] * 2.2,
        loadings[i, 1] * 2.2,
        feature,
        color="red"
    )

plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("PCA Biplot of Music Audio Features")
plt.grid()
plt.show()

print("Explained Variance:", pca.explained_variance_ratio_)

# --------------------------------------------------
# QUESTION 2: RADAR CHART
# --------------------------------------------------

selected = df[df["Genre"].isin(["Pop", "Rock", "Classical"])]

radar_features = ["Energy", "Danceability", "Valence"]

angles = np.linspace(
    0, 2 * np.pi,
    len(radar_features),
    endpoint=False
).tolist()

angles += angles[:1]

plt.figure(figsize=(7, 7))
ax = plt.subplot(111, polar=True)

for _, row in selected.iterrows():

    values = row[radar_features].tolist()
    values += values[:1]

    ax.plot(
        angles,
        values,
        linewidth=2,
        label=row["Genre"]
    )

    ax.fill(angles, values, alpha=0.10)

ax.set_xticks(angles[:-1])
ax.set_xticklabels(radar_features)
ax.set_ylim(0, 1)

plt.title("Radar Chart: Pop, Rock and Classical")
plt.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1))
plt.show()

# --------------------------------------------------
# QUESTION 3: HORIZONTAL LOLLIPOP CHART
# --------------------------------------------------

sorted_df = df.sort_values(
    "Streams_Mn",
    ascending=False
)

palette = sns.color_palette(
    "Set2",
    n_colors=df["Genre"].nunique()
)

genre_colors = dict(
    zip(df["Genre"].unique(), palette)
)

plt.figure(figsize=(10, 6))

for i, row in enumerate(sorted_df.itertuples()):

    color = genre_colors[row.Genre]

    plt.hlines(
        y=row.Genre,
        xmin=0,
        xmax=row.Streams_Mn,
        color=color,
        linewidth=2
    )

    plt.scatter(
        row.Streams_Mn,
        row.Genre,
        color=color,
        s=120
    )

    plt.text(
        row.Streams_Mn + 5,
        row.Genre,
        str(row.Streams_Mn)
    )

plt.xlabel("Streams (Millions)")
plt.ylabel("Genre")
plt.title("Music Streams by Genre")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.show()

print("\nTracks Sorted by Streams:")
print(sorted_df[["Track_ID", "Genre", "Streams_Mn"]])

# Top tracks
print("\nTop 3 Tracks:")
print(
    sorted_df[["Track_ID", "Genre", "Energy",
               "Danceability", "Valence", "Streams_Mn"]]
    .head(3)
)
