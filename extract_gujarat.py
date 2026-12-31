import xarray as xr

file_path = "C:\\Users\\baps\\OneDrive\\Preparation\\Project1\\Data\\Raw\\Day1.nc4"
ds = xr.open_dataset(file_path)

gujarat_data = ds.sel(lat=slice(20.0,24.0), lon=slice(68.0,74.5))

rainfall_data = gujarat_data['precipitation']
df = rainfall_data.to_dataframe().reset_index()
print("\n Gujarat Rainfall Data: ")
print(df.head())
print("\n Gujarat Rainfall Records: ")
print(df.shape[0])
print("\n Rainfall Statistics: ")
print(df['precipitation'].describe())

df.to_csv("C:\\Users\\baps\\OneDrive\\Preparation\\Project1\\Data\\Processed\\Gujarat_Rainfall_Data.csv", index=False)

print("\n Gujarat Rainfall Data csv file created successfully!")

print("\n Dataset shape: ")
print(df.shape)
print("\nColumn names:")
print(df.columns)

print("\nMissing values:")
print(df.isnull().sum())

print("\nRainfall statistics:")
print(df["precipitation"].describe())

print("\nPrecipitation unit:")
print(ds["precipitation"].attrs)