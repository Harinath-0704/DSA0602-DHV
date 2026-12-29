
# SET 14: NETWORK INTRUSION AND CYBERSECURITY LOG ANALYSIS

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import networkx as nx

# --------------------------------------------------
# DATASET
# --------------------------------------------------

data = {
    "Log_ID": ["L01", "L02", "L03", "L04", "L05", "L06"],
    "Attack_Type": [
        "DDoS", "Phishing", "Malware",
        "Brute Force", "SQL Injection", "DDoS"
    ],
    "Target_Server": [
        "Web", "Mail", "Database",
        "Auth", "Database", "Web"
    ],
    "Packets": [52000, 120, 3400, 8800, 450, 47000],
    "Bytes_KB": [8200, 45, 980, 620, 150, 7600],
    "Duration_sec": [340, 12, 85, 600, 30, 290],
    "Severity": [5, 3, 4, 3, 4, 5],
    "Detected_By": [
        "Firewall", "Email Filter", "Antivirus",
        "IDS", "WAF", "Firewall"
    ]
}

df = pd.DataFrame(data)

print("NETWORK INTRUSION DATASET")
print(df)

# --------------------------------------------------
# QUESTION 1: SCATTER PLOT WITH LOG10 AXES
# --------------------------------------------------

plt.figure(figsize=(9, 6))

sns.scatterplot(
    data=df,
    x="Packets",
    y="Bytes_KB",
    hue="Attack_Type",
    s=120
)

plt.xscale("log")
plt.yscale("log")

plt.xlabel("Packets (Log Scale)")
plt.ylabel("Bytes (KB) (Log Scale)")
plt.title("Network Traffic: Packets vs Bytes")
plt.grid(True, which="both", alpha=0.3)

plt.show()

# --------------------------------------------------
# QUESTION 2: NETWORK GRAPH
# --------------------------------------------------

G = nx.Graph()

for _, row in df.iterrows():

    attack = row["Attack_Type"]
    detector = row["Detected_By"]
    severity = row["Severity"]

    G.add_node(attack, node_type="Attack")
    G.add_node(detector, node_type="Detection")

    if G.has_edge(attack, detector):
        G[attack][detector]["weight"] += severity
    else:
        G.add_edge(
            attack,
            detector,
            weight=severity
        )

# Spring layout
pos = nx.spring_layout(G, seed=42)

# Node colours
node_colors = [
    "skyblue" if G.nodes[node]["node_type"] == "Attack"
    else "lightgreen"
    for node in G.nodes()
]

# Edge widths proportional to total severity
edge_widths = [
    G[u][v]["weight"] * 1.5
    for u, v in G.edges()
]

plt.figure(figsize=(11, 7))

nx.draw_networkx(
    G,
    pos,
    with_labels=True,
    node_color=node_colors,
    node_size=2200,
    font_size=9,
    width=edge_widths,
    edge_color="gray"
)

plt.title("Attack Types and Detection Layers Network")
plt.axis("off")
plt.show()

# Total severity handled by each detection layer
defence_severity = (
    df.groupby("Detected_By")["Severity"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTotal Severity by Detection Layer:")
print(defence_severity)

print(
    "\nMost critical defence layer:",
    defence_severity.idxmax()
)

# --------------------------------------------------
# QUESTION 3: PIVOT TABLE AND HEATMAP
# --------------------------------------------------

pivot_table = pd.pivot_table(
    df,
    values="Severity",
    index="Attack_Type",
    columns="Target_Server",
    aggfunc="mean",
    fill_value=0
)

print("\nSEVERITY PIVOT TABLE:")
print(pivot_table)

plt.figure(figsize=(10, 6))

sns.heatmap(
    pivot_table,
    annot=True,
    cmap="Reds",
    fmt=".1f",
    linewidths=0.5
)

plt.title("Attack Severity: Attack Type vs Target Server")
plt.xlabel("Target Server")
plt.ylabel("Attack Type")

plt.show()

# Average severity by target server
server_severity = (
    df.groupby("Target_Server")["Severity"]
    .mean()
    .sort_values(ascending=False)
)

print("\nAverage Severity by Target Server:")
print(server_severity)

print(
    "\nServer with highest average severity:",
    server_severity.idxmax()
)
