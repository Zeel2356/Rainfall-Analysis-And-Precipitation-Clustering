
import pandas as pd
from pathlib import Path

# 1. Load original dataset
input_file = Path(
    r"C:\Users\baps\OneDrive\Preparation\Project1\Data\Processed\Gujarat_Rainfall_Data.csv"
)

df = pd.read_csv(input_file)

print("\nOriginal Data Shape:")
print(df.shape)

# 2. Remove duplicate records
df = df.drop_duplicates()

# 3. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 4. Remove rows with missing essential values
df = df.dropna(
    subset=["lat", "lon", "precipitation"]
)

# 5. Check negative precipitation values
print("\nNegative Precipitation Values:")
print((df["precipitation"] < 0).sum())

# 6. Remove negative values
df = df[df["precipitation"] >= 0]

# 7. Save cleaned dataset OUTSIDE OneDrive
output_folder = Path(
    r"C:\Users\baps\Documents\Project1\Data\Processed"
)

output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "Gujarat_cleaned_Rainfall_Data.csv"

df.to_csv(output_file, index=False)

print("\nCleaned Dataset Shape:", df.shape)
print("\nCleaned Dataset CSV created successfully!")
print("File location:", output_file)
print("CSV created:", output_file)
print("Is it a file?", output_file.is_file())
import os

print("Exact CSV location:")
print(output_file.resolve())

print("File size:", output_file.stat().st_size, "bytes")

# Open the CSV file
os.startfile(output_file.resolve())