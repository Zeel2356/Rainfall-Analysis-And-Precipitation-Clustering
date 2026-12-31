import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

df = pd.read_csv(r"C:\Users\baps\OneDrive\Preparation\Project1\Data\Processed\Gujarat_Rainfall_7Days.csv")
spatial_data = df.groupby(["lat","lon"])["precipitation"].mean().reset_index()
x = spatial_data[["lon","lat","precipitation"]]
scaler = StandardScaler()
x_scaled = scaler.fit_transform(x)

kmeans = KMeans(n_clusters = 3, random_state = 42, n_init = 10)
spatial_data["clusters"]= kmeans.fit_predict(x_scaled)
print("Cluster Distribution: ")
print(spatial_data["clusters"].value_counts())
print("\n Average Rainfall Clusters: ")
print(spatial_data.groupby("clusters")["precipitation"].mean())

plt.figure(figsize = (10, 6))
scatter = plt.scatter(spatial_data["lon"], spatial_data["lat"], c = spatial_data["clusters"], cmap = "viridis", s = 35)
plt.colorbar(scatter, label = "clusters")
plt.title("K-Means Rainfall Distribution in Gujarat Region")
plt.xlabel("longitude")
plt.ylabel("latitude")
plt.tight_layout()
plt.show()

output_file = r"C:\Users\baps\OneDrive\Preparation\Project1\Data\Processed\Gujarat_7Days_Rainfall_Clusters.csv"
spatial_data.to_csv(output_file, index = False)
print("\n Cluster Distribution CSV Created Successfully!")
print(output_file)

print(spatial_data.head())
print(spatial_data.columns)
print(spatial_data.shape)
spatial_data.to_csv("Final_Clustered_Rainfall_Data.csv", index = False)
print("\n Missing Values: ")
print(spatial_data.isnull().sum())
print("\n Duplicate Rows: ")
print(spatial_data.duplicated().sum())
print("\n Clusters Distribution: ")
print(spatial_data["clusters"].value_counts())
