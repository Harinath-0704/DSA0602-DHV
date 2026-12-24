
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read CSV file
df = pd.read_csv("/content/Food_Delivery_Orders.csv")


# QUESTION 1: Three Histograms

plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.hist(df['Delivery_Time_min'], bins=np.arange(20, 61, 5))
plt.title("Bin Width = 5")
plt.xlabel("Delivery Time")
plt.ylabel("Orders")

plt.subplot(1, 3, 2)
plt.hist(df['Delivery_Time_min'], bins=np.arange(20, 61, 10))
plt.title("Bin Width = 10")
plt.xlabel("Delivery Time")

plt.subplot(1, 3, 3)
plt.hist(df['Delivery_Time_min'], bins=np.arange(15, 61, 15))
plt.title("Bin Width = 15")
plt.xlabel("Delivery Time")

plt.tight_layout()
plt.show()


# QUESTION 2: Bubble Chart

plt.figure(figsize=(8, 5))

plt.scatter(
    df['Distance_km'],
    df['Delivery_Time_min'],
    s=df['Order_Value_Rs'],
    c=df['Rating'],
    cmap='viridis',
    alpha=0.7
)

plt.colorbar(label='Rating')

# Regression line
m, b = np.polyfit(
    df['Distance_km'],
    df['Delivery_Time_min'],
    1
)

x = np.linspace(df['Distance_km'].min(),
                df['Distance_km'].max(), 100)

plt.plot(x, m*x + b, color='red')

plt.xlabel("Distance (km)")
plt.ylabel("Delivery Time (min)")
plt.title("Food Delivery Bubble Chart")
plt.show()

print("Regression slope:", m)


# QUESTION 3: Stacked Bar Chart

# Calculate travel time
df['Travel_Time_min'] = (
    df['Delivery_Time_min'] - df['Prep_Time_min']
)

# Select required columns
data = df.set_index('Order_ID')[
    ['Prep_Time_min', 'Travel_Time_min']
]

# Draw stacked bar chart
data.plot(kind='bar', stacked=True, figsize=(8, 5))

plt.title("Preparation Time and Travel Time")
plt.xlabel("Order ID")
plt.ylabel("Time (Minutes)")
plt.show()

# Display travel time
print("Travel Time:")
print(df[['Order_ID', 'Travel_Time_min']])

# Find maximum travel time
print("Order with maximum travel time:")
print(df.loc[df['Travel_Time_min'].idxmax(),
             ['Order_ID', 'Travel_Time_min']])
