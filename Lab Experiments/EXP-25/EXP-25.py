
import pandas as pd
import plotly.graph_objects as go

# Create dataset
data = {
    'Shipment_ID': ['SH1', 'SH2', 'SH3', 'SH4', 'SH5', 'SH6'],
    'Origin_Hub': ['Chennai', 'Mumbai', 'Chennai',
                   'Delhi', 'Mumbai', 'Delhi'],
    'Destination': ['Delhi', 'Kolkata', 'Bengaluru',
                    'Guwahati', 'Delhi', 'Chennai'],
    'Mode': ['Rail', 'Road', 'Road', 'Air', 'Rail', 'Road'],
    'Weight_kg': [1200, 800, 450, 150, 1500, 950],
    'Distance_km': [2180, 1960, 350, 1900, 1400, 2180],
    'Transit_Days': [4, 6, 1, 1, 3, 7],
    'On_Time': ['Yes', 'No', 'Yes', 'Yes', 'Yes', 'No']
}

df = pd.DataFrame(data)

# Save dataset
df.to_csv('Logistics_Shipments.csv', index=False)

# Create Sankey nodes
nodes = (
    list(df['Origin_Hub'].unique()) +
    list(df['Mode'].unique()) +
    list(df['Destination'].unique())
)

nodes = list(dict.fromkeys(nodes))
node_index = {name: i for i, name in enumerate(nodes)}

sources = []
targets = []
values = []

# Origin to Mode and Mode to Destination
for _, row in df.iterrows():

    origin = row['Origin_Hub']
    mode = row['Mode']
    destination = row['Destination']
    weight = row['Weight_kg']

    sources.append(node_index[origin])
    targets.append(node_index[mode])
    values.append(weight)

    sources.append(node_index[mode])
    targets.append(node_index[destination])
    values.append(weight)

# Draw Sankey diagram
fig = go.Figure(data=[go.Sankey(
    node=dict(
        label=nodes,
        pad=20,
        thickness=20
    ),
    link=dict(
        source=sources,
        target=targets,
        value=values
    )
)])

fig.update_layout(
    title_text='Logistics Shipment Weight Flow',
    font_size=12
)

fig.show()

# Identify busiest origin-destination corridor
corridor = df.groupby(
    ['Origin_Hub', 'Destination']
)['Weight_kg'].sum().sort_values(ascending=False)

print("Busiest Shipment Corridor:")
print(corridor)
