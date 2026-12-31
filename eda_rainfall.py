import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"C:\Users\baps\OneDrive\Preparation\Project1\Data\Processed\Gujarat_cleaned_Rainfall_Data.csv")
print(df.info())
print("\n Dataset statistics: ")
print(df.describe())
print("\n Average Rainfall: ")
print(df["precipitation"].mean())
print("\n Maximum Rainfall: ")
print(df["precipitation"].max())
print("\n Minimum Rainfall: ")
print(df["precipitation"].min())
print("\n Missing values: ")
print(df["precipitation"].isnull().sum())

plt.figure(figsize=(10,5))
sns.histplot(df["precipitation"], bins=30, kde=True)
plt.xlabel("Precipitation")
plt.ylabel("Frequency")
plt.title("Distribution of Rainfall Data")
plt.tight_layout()
plt.show()

plt.figure(figsize=(10,5))
sns.boxplot(x=df["precipitation"])
plt.title("Boxplot of Rainfall Data")
plt.xlabel("precipitation")
plt.tight_layout()
plt.show()

Q1 = df["precipitation"].quantile(0.25)
Q3 = df["precipitation"].quantile(0.75)
IQR = Q3 - Q1
lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR
outliers = df[(df["precipitation"] < lower_limit) | (df["precipitation"] > upper_limit)]
print("Q1: ",Q1)
print("Q3: ",Q3)
print("IQR: ",IQR)
print("Number of potential outliers: ", len(outliers))
