import pandas as pd
import xarray as xr
from pathlib import Path
raw_folder = Path("C:\\Users\\baps\\OneDrive\\Preparation\\Project1\\Data\\Raw")
print("Folder exists:", raw_folder.exists())

files = list(raw_folder.iterdir())

print("\nFiles found in Raw folder:")

for file in files:
    print(file.name)

print("\nTotal files:", len(files))

print("\nNetCDF files:")
nc_files = list(raw_folder.glob("*.nc"))

for file in nc_files:
    print(file.name)

print("\nTotal NetCDF files:", len(nc_files))
ds = xr.open_mfdataset(files,combine = "by_coords")
print("\n combined dataset: ")
print(ds)
gujarat = ds.sel(lon = slice(68.0,74.5), lat = slice(20.0,24.8))
rainfall = gujarat["precipitation"]
df = rainfall.to_dataframe().reset_index()
print("\n combined rainfall data: ")
print(df.head())
print("\n Dataset shape: ")
print(df.shape)
output_folder = Path("C:\\Users\\baps\\OneDrive\\Preparation\\Project1\\Data\\Processed")
output_folder.mkdir(parents = True, exist_ok = True)
output_file = output_folder / "Gujarat_Rainfall_7Days.csv"
df.to_csv(output_file, index = False)
print("\n 7 Day Rainfall CSV file created successfully! ")
print(output_file)
ds.close()
print("\nCSV verification:")
print("File exists:", output_file.exists())
print("File size:", output_file.stat().st_size, "bytes")
print("Number of dates:", df["time"].nunique())
print("Dates included:")
print(df["time"].unique())