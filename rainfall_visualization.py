import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns 

df = pd.read_csv(r"C:\Users\baps\OneDrive\Preparation\Project1\Data\Processed\Gujarat_Rainfall_7Days_with_Categoriesv2.csv")
rainfall_category_counts = df["Rainfall_category"].value_counts()

plt.figure(figsize = (11, 6))
sns.barplot(x = rainfall_category_counts.index, y = rainfall_category_counts.values)
plt.title("Rainfall Intensity Distribution in Gujarat")
plt.xlabel("Rainfall Category")
plt.ylabel("Number of Observations")
plt.xticks(rotation = 35)
plt.tight_layout()
plt.show()

plt.figure(figsize = (9, 7))
plt.pie(rainfall_category_counts.values, labels = None, autopct = lambda pct: f"{pct:.1f}%" if pct >= 1 else '', startangle = 90, pctdistance = 0.7)
plt.title("Percentage Distribution of Rainfall Categories in Gujarat")
plt.legend(rainfall_category_counts.index, title = "Rainfall Categories", loc = "center left", bbox_to_anchor = (1, 0.5))
plt.tight_layout()
plt.show()