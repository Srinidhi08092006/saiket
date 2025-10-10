import pandas as pd

# Load the dataset
df = pd.read_csv("customers.csv")

# Display the dataset overview
print("🔹 Dataset Overview:")
print(df.head())

# Sort data by Tenure (ascending)
sorted_df = df.sort_values(by="Tenure", ascending=True)
print("\n🔹 Customers sorted by Tenure (Shortest to Longest):")
print(sorted_df)

# Sort data by Tenure (descending)
sorted_desc = df.sort_values(by="Tenure", ascending=False)
print("\n🔹 Customers sorted by Tenure (Longest to Shortest):")
print(sorted_desc)

# Filter only churned customers
churned_customers = df[df["Churn"] == "Yes"]
print("\n🔹 Customers who have churned:")
print(churned_customers)

# Optionally, save the filtered data to a new CSV file
churned_customers.to_csv("churned_customers.csv", index=False)
print("\n✅ Filtered churned customer data saved to 'churned_customers.csv'")
