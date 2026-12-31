import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\baps\OneDrive\Preparation\Project1\Data\Processed\Gujarat_cleaned_Rainfall_Data.csv")

plt.figure(figsize=(10,7))
scatter = plt.scatter(df["lon"], df["lat"], c=df["precipitation"], cmap = "Blues", s = 12)
plt.colorbar(scatter, label = "precipitation")
plt.title("Satellite-based precipitation data over Gujarat")
plt.xlabel("longitude")
plt.ylabel("latitude")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

