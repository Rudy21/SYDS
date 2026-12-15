from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/orders_raw.csv")
print("Shape:", df.shape)
print("\nPreview:\n", df.head())
print("\nTypes:\n", df.dtypes)
print("\nMissing:\n", df.isna().sum())
print("\nDuplicates:", df.duplicated().sum())
print("\nStatistics:\n", df.describe(include="all"))
print("\nRevenue by city:\n", df.groupby("city")["amount"].sum())
Path("outputs").mkdir(exist_ok=True)
sns.countplot(data=df, x="city")
plt.xticks(rotation=25); plt.tight_layout()
plt.savefig("outputs/orders_by_city.png"); plt.close()
sns.histplot(df["amount"].dropna(), kde=True)
plt.tight_layout(); plt.savefig("outputs/amount_distribution.png"); plt.close()
