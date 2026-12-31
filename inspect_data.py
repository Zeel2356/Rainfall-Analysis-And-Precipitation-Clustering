import xarray as xr

file_path = "C:\\Users\\baps\\OneDrive\\Preparation\\Project1\\Data\\Raw\\Day1.nc4"
ds = xr.open_dataset(file_path)
print("\n Dataset Information")
print(ds)
print("\n Dataset Variables")
print(list(ds.data_vars))
print("\n Dataset Coordinates")
print(ds.coords)
print("\n Dataset Dimensions")
print(ds.dims)
print("\n Metadata Information")
print(ds.attrs)
