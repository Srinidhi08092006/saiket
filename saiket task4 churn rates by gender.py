import pandas as pd
import matplotlib.pyplot as plt

# Sample dataset (Gender & Churn status)
data = {
    'CustomerID': range(1, 21),
    'Gender': ['Male','Female','Male','Female','Male','Female','Male','Male','Female','Male',
               'Female','Male','Female','Male','Female','Male','Female','Male','Female','Male'],
    'Churn': ['Yes','No','No','Yes','Yes','No','No','No','Yes','No',
              'Yes','No','No','Yes','No','Yes','No','Yes','No','No']
}

# Create DataFrame
df = pd.DataFrame(data)

# Create Pivot Table
pivot_table = pd.pivot_table(df, 
                             values='CustomerID', 
                             index='Gender', 
                             columns='Churn', 
                             aggfunc='count', 
                             fill_value=0)

print("Pivot Table (Churn counts by Gender):\n", pivot_table)

# Plot Clustered Bar Chart
pivot_table.plot(kind='bar', figsize=(8,6), color={'Yes':'red', 'No':'green'})

plt.title("Churn Rates by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")
plt.legend(title="Churn Status")
plt.xticks(rotation=0)
plt.show()
