
import pandas as pd

# Create EV Charging Sessions Dataset
data = {
    'Session_ID': ['E01', 'E02', 'E03', 'E04', 'E05', 'E06'],
    'Station_City': [
        'Chennai', 'Bengaluru', 'Chennai',
        'Hyderabad', 'Bengaluru', 'Hyderabad'
    ],
    'Charger_Type': ['Fast', 'Slow', 'Fast', 'Slow', 'Fast', 'Fast'],
    'Start_Hour': [8, 14, 19, 22, 18, 7],
    'Energy_kWh': [32.5, 18.2, 40.1, 15.6, 36.8, 28.4],
    'Duration_min': [45, 120, 55, 150, 50, 40],
    'Cost_Rs': [520, 260, 640, 230, 590, 455],
    'Session_Date': [
        '2025-01-06', '2025-01-06',
        '2025-02-10', '2025-02-10',
        '2025-03-14', '2025-03-14'
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# Convert date column
df['Session_Date'] = pd.to_datetime(df['Session_Date'])

# Add Cost per kWh column
df['Cost_per_kWh'] = df['Cost_Rs'] / df['Energy_kWh']

# Save dataset as CSV
df.to_csv('EV_Charging_Sessions.csv', index=False)

# Display dataset
print(df)

print("\nDataset created successfully!")
