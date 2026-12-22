import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
df = pd.read_csv("/EV_Charging_Sessions.csv")
sns.violinplot(x='Charger_Type', y='Duration_min', data=df)
sns.stripplot(x='Charger_Type', y='Duration_min',
              data=df, jitter=True, color='black')

plt.title("Charging Duration Comparison")
plt.xlabel("Charger Type")
plt.ylabel("Duration (Minutes)")

plt.show()
print(df.groupby('Charger_Type')['Duration_min'].median())
