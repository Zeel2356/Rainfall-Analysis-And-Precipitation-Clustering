import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"C:\Users\baps\OneDrive\Preparation\Project1\Data\Processed\Gujarat_Rainfall_7Days.csv")
df["time"] = pd.to_datetime(df["time"])
daily_average_rainfall = df.groupby("time")["precipitation"].mean()
print("Daily Average Rainfall: ")
print(daily_average_rainfall)
print("\n Wettest Day: ")
print(daily_average_rainfall.idxmax(),daily_average_rainfall.max())
print("\n Driest Day: ")
print(daily_average_rainfall.idxmin(),daily_average_rainfall.min())

plt.figure(figsize=(10, 5))
sns.lineplot(x = daily_average_rainfall.index, y = daily_average_rainfall.values, marker = "o")
plt.title("Daily Average Precipitation in Gujarat")
plt.xlabel("Date")
plt.ylabel("Average Precipitation")
plt.xticks(rotation = 45)
plt.tight_layout()
plt.show()

