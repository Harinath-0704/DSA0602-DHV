import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("/EV_Charging_Sessions.csv")
df['Cost_per_kWh'] = df['Cost_Rs'] / df['Energy_kWh']
print(df[['Session_ID', 'Cost_per_kWh']])
city_cost = df.groupby('Station_City')['Cost_per_kWh'].mean()
city_cost = city_cost.sort_values(ascending=False)
plt.scatter(city_cost.values, city_cost.index)
plt.xlabel("Average Cost per kWh")
plt.ylabel("Station City")
plt.title("City-wise Charging Cost")
plt.grid()
plt.show()
print(city_cost)
