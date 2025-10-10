import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Create synthetic dataset
np.random.seed(42)
data = {
    "CustomerID": range(1, 101),
    "Tenure": np.random.randint(1, 60, 100),   # tenure in months
    "MonthlyCharges": np.random.randint(20, 120, 100),  # monthly charges
    "Churn": np.random.choice(["Yes", "No"], size=100, p=[0.3, 0.7])  # churn status
}

df = pd.DataFrame(data)

# Group tenure and monthly charges into bins
df["TenureGroup"] = pd.cut(df["Tenure"], bins=[0,12,24,36,48,60], labels=["0-12","13-24","25-36","37-48","49-60"])
df["ChargeGroup"] = pd.cut(df["MonthlyCharges"], bins=[20,40,60,80,100,120], labels=["20-40","41-60","61-80","81-100","101-120"])

# Compute churn rate (1 for Yes, 0 for No)
df["ChurnFlag"] = df["Churn"].apply(lambda x: 1 if x=="Yes" else 0)

# Pivot table for churn rates
heatmap_data = df.pivot_table(values="ChurnFlag", index="TenureGroup", columns="ChargeGroup", aggfunc="mean")

print("\nChurn Rate Heatmap Data:\n", heatmap_data)

# Plot heatmap using matplotlib
plt.figure(figsize=(8,6))
plt.imshow(heatmap_data, cmap="coolwarm", aspect="auto")

# Add colorbar
plt.colorbar(label="Churn Rate")

# Set ticks
plt.xticks(range(len(heatmap_data.columns)), heatmap_data.columns, rotation=45)
plt.yticks(range(len(heatmap_data.index)), heatmap_data.index)

# Annotate values
for i in range(len(heatmap_data.index)):
    for j in range(len(heatmap_data.columns)):
        value = heatmap_data.iloc[i, j]
        if not np.isnan(value):
            plt.text(j, i, f"{value:.2f}", ha="center", va="center", color="black")

# Labels
plt.title("Heatmap of Monthly Charges vs Tenure (Churn Rate)")
plt.xlabel("Monthly Charges Group")
plt.ylabel("Tenure Group (Months)")
plt.show()
