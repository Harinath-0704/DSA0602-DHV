
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import folium

# Create dataset directly inside Python
data = {
    "Site_ID": ["W1", "W2", "W3", "W4", "W5", "W6"],
    "River": [
        "Ganga", "Yamuna", "Cauvery",
        "Godavari", "Krishna", "Narmada"
    ],
    "Latitude": [25.32, 28.61, 12.30, 17.00, 16.51, 22.72],
    "Longitude": [82.99, 77.23, 76.65, 81.78, 80.64, 75.86],
    "pH": [7.8, 7.4, 7.6, 7.9, 8.1, 7.7],
    "DO_mg_L": [6.2, 2.1, 7.0, 6.5, 5.8, 6.9],
    "BOD_mg_L": [3.5, 18.0, 2.1, 2.8, 4.0, 2.4],
    "Coliform_MPN": [2400, 120000, 800, 1500, 3200, 900],
    "Season": [
        "Premonsoon", "Premonsoon", "Monsoon",
        "Monsoon", "Postmonsoon", "Postmonsoon"
    ]
}

df = pd.DataFrame(data)

print("RIVER WATER QUALITY DATASET")
print(df)


# ------------------------------------------------
# QUESTION 1: Coliform Bar Charts
# Linear scale and Logarithmic scale
# ------------------------------------------------

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Linear scale
axes[0].bar(
    df["River"],
    df["Coliform_MPN"],
    color="skyblue"
)
axes[0].set_title("Coliform Count - Linear Scale")
axes[0].set_xlabel("River")
axes[0].set_ylabel("Coliform MPN")
axes[0].tick_params(axis="x", rotation=45)
axes[0].grid(axis="y", alpha=0.3)

# Logarithmic scale
axes[1].bar(
    df["River"],
    df["Coliform_MPN"],
    color="orange"
)
axes[1].set_yscale("log")
axes[1].set_title("Coliform Count - Logarithmic Scale")
axes[1].set_xlabel("River")
axes[1].set_ylabel("Coliform MPN (Log Scale)")
axes[1].tick_params(axis="x", rotation=45)
axes[1].grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.show()


# ------------------------------------------------
# QUESTION 2: Interactive Folium Map
# ------------------------------------------------

# Assign DO category
def do_category(do):
    if do >= 6:
        return "Good"
    elif do >= 4:
        return "Moderate"
    else:
        return "Poor"

def category_color(category):
    if category == "Good":
        return "green"
    elif category == "Moderate":
        return "orange"
    else:
        return "red"

df["DO_Category"] = df["DO_mg_L"].apply(do_category)

# Create map centered on the river sites
river_map = folium.Map(
    location=[21.0, 79.0],
    zoom_start=5
)

# Add CircleMarkers
for _, row in df.iterrows():

    popup_text = f"""
    <b>Site ID:</b> {row['Site_ID']}<br>
    <b>River:</b> {row['River']}<br>
    <b>pH:</b> {row['pH']}<br>
    <b>DO:</b> {row['DO_mg_L']} mg/L<br>
    <b>BOD:</b> {row['BOD_mg_L']} mg/L<br>
    <b>Coliform:</b> {row['Coliform_MPN']}<br>
    <b>Season:</b> {row['Season']}<br>
    <b>DO Category:</b> {row['DO_Category']}
    """

    folium.CircleMarker(
        location=[row["Latitude"], row["Longitude"]],
        radius=9,
        color=category_color(row["DO_Category"]),
        fill=True,
        fill_color=category_color(row["DO_Category"]),
        fill_opacity=0.8,
        popup=folium.Popup(popup_text, max_width=300),
        tooltip=row["River"]
    ).add_to(river_map)

# Add layer control
folium.LayerControl().add_to(river_map)

# Save interactive map
river_map.save("River_Water_Quality_Map.html")

print("\nInteractive map saved as River_Water_Quality_Map.html")


# ------------------------------------------------
# QUESTION 3: BOD vs DO Scatter Plot
# ------------------------------------------------

plt.figure(figsize=(9, 6))

plt.scatter(
    df["DO_mg_L"],
    df["BOD_mg_L"],
    color="blue",
    s=100,
    edgecolor="black"
)

# Shade region where BOD exceeds 3 mg/L
ax = plt.gca()
ax.axhspan(
    3,
    df["BOD_mg_L"].max() + 2,
    color="red",
    alpha=0.15,
    label="BOD above 3 mg/L"
)

# Label each river
for i in range(len(df)):
    plt.annotate(
        df["River"][i],
        (df["DO_mg_L"][i], df["BOD_mg_L"][i]),
        xytext=(5, 5),
        textcoords="offset points"
    )

plt.xlabel("Dissolved Oxygen (mg/L)")
plt.ylabel("Biochemical Oxygen Demand (mg/L)")
plt.title("BOD vs Dissolved Oxygen")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()


# ------------------------------------------------
# DISPLAY WATER QUALITY RESULTS
# ------------------------------------------------

print("\nDO CATEGORY BY RIVER")
print(df[["River", "DO_mg_L", "DO_Category"]])

print("\nMOST POLLUTED SITE")
print(
    df.loc[
        df["BOD_mg_L"].idxmax(),
        ["Site_ID", "River", "BOD_mg_L", "DO_mg_L", "Coliform_MPN"]
    ]
)


# ------------------------------------------------
# SAVE CSV FILE FOR TABLEAU
# ------------------------------------------------

df.to_csv("River_Water_Quality.csv", index=False)

print("\nCSV file created: River_Water_Quality.csv")
