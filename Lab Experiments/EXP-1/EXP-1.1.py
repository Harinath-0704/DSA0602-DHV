import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("/EV_Charging_Sessions.csv")
plt.figure(figsize=(6, 6))
ax = plt.subplot(111, projection='polar')
angles = df['Start_Hour'] * 3.14159 / 12
ax.bar(angles, df['Energy_kWh'], width=0.5)
ax.set_title("Radial Bar Chart")
plt.show()
plt.bar(df['Start_Hour'], df['Energy_kWh'])
plt.xlabel("Start Hour")
plt.ylabel("Energy (kWh)")
plt.title("Cartesian Bar Chart")
plt.show()
