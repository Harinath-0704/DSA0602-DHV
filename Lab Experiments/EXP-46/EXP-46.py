
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from scipy.stats import probplot

# Create dataset
data = {
    'Incident_ID': ['FF1', 'FF2', 'FF3', 'FF4', 'FF5', 'FF6'],
    'State': ['Uttarakhand', 'Odisha', 'Madhya Pradesh',
              'Himachal Pradesh', 'Telangana', 'Chhattisgarh'],
    'Month': ['Apr', 'Mar', 'May', 'Jun', 'Feb', 'Apr'],
    'Temperature_C': [34, 36, 41, 30, 33, 39],
    'Humidity_pct': [22, 18, 12, 30, 28, 15],
    'Wind_kmh': [18, 15, 20, 12, 10, 22],
    'Area_Burned_ha': [450, 820, 1250, 120, 60, 980],
    'Fire_Weather_Index': [62, 70, 85, 40, 35, 78]
}

df = pd.DataFrame(data)

# Original and transformed values
original = df['Area_Burned_ha']
transformed = np.log1p(original)

# Draw Q-Q plots
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
probplot(original, dist="norm", plot=plt)
plt.title("Q-Q Plot Before Transformation")

plt.subplot(1, 2, 2)
probplot(transformed, dist="norm", plot=plt)
plt.title("Q-Q Plot After Log1p Transformation")

plt.tight_layout()
plt.show()

# Calculate skewness
print("Original Skewness:", stats.skew(original))
print("Transformed Skewness:", stats.skew(transformed))

