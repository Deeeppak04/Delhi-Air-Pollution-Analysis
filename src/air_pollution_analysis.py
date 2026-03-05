import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("Delhi Air Pollution Analysis Project Started")

# Dataset path
file_path = "data/delhi_air_quality.csv"

try:
    data = pd.read_csv(file_path)

    print("\nDataset Loaded Successfully\n")

    print("First 5 rows of dataset:")
    print(data.head())

    print("\nDataset Information:")
    print(data.info())

    print("\nChecking Missing Values:")
    print(data.isnull().sum())

except FileNotFoundError:
    print("\nDataset not found.")
    print("Please place the dataset inside the data folder.")

# Creating a proper datetime column
data['date'] = pd.to_datetime(data[['year', 'month', 'day']])

# Plot PM2.5 trend
plt.figure(figsize=(10,5))
plt.plot(data['date'], data['PM2.5'], marker='o')

plt.title("PM2.5 Pollution Trend in Delhi")
plt.xlabel("Date")
plt.ylabel("PM2.5 Level")
plt.xticks(rotation=45)

plt.tight_layout()

# Save the graph
plt.savefig("images/PM25_trend.png")

plt.show()

# -------------------------------
# Multiple Pollutant Comparison
# -------------------------------

plt.figure(figsize=(10,5))

plt.plot(data['date'], data['PM2.5'], label="PM2.5", marker='o')
plt.plot(data['date'], data['PM10'], label="PM10", marker='s')
plt.plot(data['date'], data['NO2'], label="NO2", marker='^')

plt.title("Comparison of Major Air Pollutants in Delhi")
plt.xlabel("Date")
plt.ylabel("Pollution Level")

plt.legend()

plt.xticks(rotation=45)

plt.tight_layout()

# Save the graph
plt.savefig("images/pollutant_comparison.png")

plt.show()

# --------------------------------------------
# MONTHLY PM2.5 TREND ANALYSIS
# --------------------------------------------

print("\nCreating Monthly Pollution Trend...")

# Calculate monthly average PM2.5
monthly_pm25 = data.groupby('month')['PM2.5'].mean()

plt.figure(figsize=(12,6))

plt.bar(monthly_pm25.index, monthly_pm25.values)

plt.title("Average Monthly PM2.5 Levels in Delhi")
plt.xlabel("Month")
plt.ylabel("Average PM2.5 Level")

plt.xticks(range(1,13))

plt.grid(axis='y')

plt.savefig("images/monthly_pm25_trend.png")
plt.show()