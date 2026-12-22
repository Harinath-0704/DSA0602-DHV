import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
df = pd.read_csv("/Air_Quality_Index.csv")
order = ['Good', 'Satisfactory', 'Poor',
         'Very Poor', 'Severe']
df['AQI_Category'] = pd.Categorical(
    df['AQI_Category'],
    categories=order,
    ordered=True
)
sns.countplot(x='AQI_Category',
              data=df,
              order=order,
              palette='Reds')

plt.title("AQI Category Count")
plt.xlabel("AQI Category")
plt.ylabel("Number of Readings")
plt.xticks(rotation=20)
plt.show()
print(df['AQI_Category'].value_counts().sort_index())
