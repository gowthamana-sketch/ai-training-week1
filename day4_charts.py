
import pandas as pd
import matplotlib.pyplot as plt

# Read employee data
df = pd.read_csv("employees.csv")

# Create 4 charts in one figure
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# 1. Line chart
axes[0, 0].plot(df["name"], df["salary"], marker="o")
axes[0, 0].set_title("Employee Salary - Line Chart")
axes[0, 0].set_xlabel("Employee Name")
axes[0, 0].set_ylabel("Salary")
axes[0, 0].tick_params(axis="x", rotation=45)

# 2. Bar chart
axes[0, 1].bar(df["name"], df["salary"])
axes[0, 1].set_title("Employee Salary - Bar Chart")
axes[0, 1].set_xlabel("Employee Name")
axes[0, 1].set_ylabel("Salary")
axes[0, 1].tick_params(axis="x", rotation=45)

# 3. Histogram
axes[1, 0].hist(df["salary"], bins=5)
axes[1, 0].set_title("Salary Distribution")
axes[1, 0].set_xlabel("Salary")
axes[1, 0].set_ylabel("Frequency")

# 4. Scatter plot
axes[1, 1].scatter(df["id"], df["salary"])
axes[1, 1].set_title("Employee ID vs Salary")
axes[1, 1].set_xlabel("Employee ID")
axes[1, 1].set_ylabel("Salary")

plt.tight_layout()
plt.show()
