import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("customers.csv")

# Count of churned vs non-churned customers
churn_count = df["Churn"].value_counts()

# Display the count in terminal
print("🔹 Churn Count Summary:")
print(churn_count)

# Create a column chart
plt.figure(figsize=(6,4))
bars = plt.bar(churn_count.index, churn_count.values, color=['skyblue', 'salmon'])

# Add labels on top of bars
for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() - 0.2,
             str(int(bar.get_height())), ha='center', va='bottom', fontsize=12, fontweight='bold')

# Formatting
plt.title("Churn Count Visualization", fontsize=14, fontweight='bold')
plt.xlabel("Churn Status", fontsize=12)
plt.ylabel("Number of Customers", fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()

# Show the chart
plt.show()
