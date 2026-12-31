import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"C:\Users\baps\OneDrive\Preparation\Project1\Data\Processed\Gujarat_Rainfall_7Days.csv")

spatial_rainfall = df.groupby(["lat","lon"])["precipitation"].mean().reset_index()
spatial_grid = spatial_rainfall.pivot(index = "lat", columns = "lon", values = "precipitation")

plt.figure(figsize=(12, 7))
sns.heatmap( spatial_grid, cmap = "YlGnBu")
plt.title("Average Spatial Rainfall Distribution - Gujarat")
plt.xlabel("longitude")
plt.ylabel("latitude")
plt.tight_layout()
plt.show()

