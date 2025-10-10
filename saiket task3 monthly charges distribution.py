import pandas as pd
import matplotlib.pyplot as plt

# ✅ Use the same dataset directly (no need to read CSV file)
data = {
    "CustomerID": ["C001","C002","C003","C004","C005","C006","C007","C008","C009","C010"],
    "Name": ["John","Anita","Ravi","Meena","Karan","Sita","Arun","Lakshmi","Raj","Deepa"],
    "MonthlyCharges": [45,70,55,90,65,30,40,75,85,60]
}

df = pd.DataFrame(data)

# Display basic statistics
print("🔹 Monthly Charges - Statistical Summary:")
print(df["MonthlyCharges"].describe())

# Calculate extra metrics
avg = df["MonthlyCharges"].mean()
median = df["MonthlyCharges"].median()
std_dev = df["MonthlyCharges"].std()

print(f"\nAverage Monthly Charge: {avg:.2f}")
print(f"Median Monthly Charge: {median:.2f}")
print(f"Standard Deviation: {std_dev:.2f}")

# ✅ Create a Box Plot
plt.figure(figsize=(6,5))
plt.boxplot(df["MonthlyCharges"], vert=True, patch_artist=True, boxprops=dict(facecolor="lightgreen"))
plt.title("Monthly Charges Box Plot", fontsize=14, fontweight='bold')
plt.ylabel("Monthly Charges (in $)", fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()

plt.show()
