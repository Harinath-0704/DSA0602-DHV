import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
df = pd.read_csv("/Air_Quality_Index.csv")
data = df.set_index('Station')[['PM2_5', 'PM10', 'NO2']]
sns.heatmap(data, annot=True, cmap='viridis')
plt.title("Air Quality Pollutant Heatmap")
plt.xlabel("Pollutants")
plt.ylabel("Stations")
plt.show()
