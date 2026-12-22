import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
df = pd.read_csv("/Air_Quality_Index.csv")
data = pd.melt(df,
    id_vars=['Station'],
    value_vars=['PM2_5', 'PM10', 'NO2'],
    var_name='Pollutant',
    value_name='Level')
sns.barplot(x='Station', y='Level',
            hue='Pollutant', data=data)
plt.axhline(60, color='red', linestyle='--')

plt.title("Air Pollution by Station")
plt.xlabel("Station")
plt.ylabel("Pollutant Level (µg/m³)")
plt.xticks(rotation=30)
plt.show()
print(data[data['Level'] > 60])
