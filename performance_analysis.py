# Employee Performance Visualization Script
# Email for verification: 22f3001098@ds.study.iitm.ac.in

import pandas as pd
import matplotlib.pyplot as plt

# 1. Load dataset
df = pd.read_csv("employees.csv")

# 2. Calculate frequency count for "Marketing" department
marketing_count = df[df['department'] == 'Marketing'].shape[0]

# 3. Print the frequency count
print("Frequency count for Marketing department:", marketing_count)

# 4. Create histogram (department distribution)
plt.figure(figsize=(10, 6))
df['department'].value_counts().plot(kind='bar')
plt.title("Employee Count by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")

# 5. Save visualization as PNG for embedding
plt.tight_layout()
plt.savefig("department_histogram.png")

print("Histogram saved as department_histogram.png")
