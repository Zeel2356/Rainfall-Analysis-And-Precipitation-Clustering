import pandas as pd

df = pd.read_csv(r"C:\Users\baps\OneDrive\Preparation\Project1\Data\Processed\Gujarat_Rainfall_7Days.csv")

def classify_rainfall(value):
    if value < 0:
        return "No Rainfall"
    elif value < 2.5:
        return " Very Light Rainfall"
    elif value < 15.6:
        return "Light Rainfall"
    elif value < 64.5:
        return "Moderate Rainfall"
    elif value < 115.6:
        return "Heavy Rainfall"
    elif value < 204.5:
        return "Very Heavy Rainfall"
    else:
        return "Extremely Heavy Rainfall"
df["Rainfall_category"] = df["precipitation"].apply(classify_rainfall)
print("Rainfall Category Distribution: ")
print(df["Rainfall_category"].value_counts())
print("\n Average Precipitation by Category: ")
print(df.groupby("Rainfall_category")["precipitation"].mean())
output_file = r"c:\users\baps\onedrive\preparation\project1\data\processed\Gujarat_Rainfall_7Days_with_Categoriesv2.csv"
df.to_csv(output_file, index = False)
print("\n Classified Rainfall Dataset Saved Successfully!")
print(output_file)
