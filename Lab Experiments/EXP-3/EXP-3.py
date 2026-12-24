
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import statsmodels.api as sm
from statsmodels.nonparametric.smoothers_lowess import lowess

# Read CSV dataset
df = pd.read_csv("/content/Crop_Yield_Data.csv")


# QUESTION 1: Scatter Plot with LOWESS

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x='Rainfall_mm',
    y='Yield_t_ha',
    hue='Crop',
    style='Irrigation',
    s=100
)

# LOWESS smoothing curve
smooth = lowess(
    df['Yield_t_ha'],
    df['Rainfall_mm'],
    frac=0.8
)

plt.plot(smooth[:, 0], smooth[:, 1],
         color='red', label='LOWESS')

plt.title("Rainfall vs Crop Yield")
plt.xlabel("Rainfall (mm)")
plt.ylabel("Yield (t/ha)")
plt.legend()
plt.show()


# QUESTION 2: Linear Model using OLS

X = sm.add_constant(df['Fertilizer_kg_ha'])
Y = df['Yield_t_ha']

model = sm.OLS(Y, X).fit()

print("OLS Model Summary:")
print(model.summary())

# Dose-response curve
plt.figure(figsize=(8, 5))

sns.regplot(
    data=df,
    x='Fertilizer_kg_ha',
    y='Yield_t_ha',
    ci=95
)

plt.title("Fertilizer vs Crop Yield")
plt.xlabel("Fertilizer (kg/ha)")
plt.ylabel("Yield (t/ha)")
plt.show()


# QUESTION 3: Boxplot with Mean

plt.figure(figsize=(7, 5))

sns.boxplot(
    data=df,
    x='Irrigation',
    y='Yield_t_ha',
    showmeans=True
)

plt.title("Irrigation vs Crop Yield")
plt.xlabel("Irrigation")
plt.ylabel("Yield (t/ha)")
plt.show()

# Display average yield
print("Average Yield:")
print(df.groupby('Irrigation')['Yield_t_ha'].mean())
