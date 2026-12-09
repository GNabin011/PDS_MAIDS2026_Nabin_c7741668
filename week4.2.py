import numpy as np
import pandas as pd
import ssl
ssl._create_default_https_context = ssl._create_unverified_context
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats


np.random.seed(42)
df = pd.DataFrame({
    'X1': np.random.rand(100),
    'X2': np.random.rand(100) * 0.9 + 0.1,
    'X3': np.random.rand(100),
    'X4': -np.random.rand(100),
    'X5': np.random.rand(100),
    'X6': np.random.rand(100),
    'Category': ['A', 'B'] * 50  # Non-numeric column to test numeric_only
})

# 1. Compute correlation between numeric columns
correlation_matrix = df.corr(numeric_only=True)
print("Correlation Matrix:")
print(correlation_matrix)

#Section B
# # Initial salary dataset
salary_df = pd.DataFrame({
    "Salary": [28000, 30000, 32000, 29000, 31000, 30500, 29500]
})

 # 1. Compute initial statistics
mean_init = salary_df["Salary"].mean()
median_init = salary_df["Salary"].median()
std_init = salary_df["Salary"].std(ddof=1)
skew_init = salary_df["Salary"].skew()

print("\n--- Initial Salary Stats ---")
print(f"Mean: {mean_init:.2f}, Median: {median_init:.2f}, Std: {std_init:.2f}, Skewness: {skew_init:.2f}")

# 2. Add an executive salary outlier
salary_with_outlier = pd.concat([salary_df, pd.DataFrame({"Salary": [250000]})], ignore_index=True)

#3. statistics with outlier
mean_new = salary_with_outlier["Salary"].mean()
median_new = salary_with_outlier["Salary"].median()
std_new = salary_with_outlier["Salary"].std(ddof=1)
skew_new = salary_with_outlier["Salary"].skew()

print("\n--- Salary Stats with Outlier (£250,000) ---")
print(f"Mean: {mean_new:.2f}, Median: {median_new:.2f}, Std: {std_new:.2f}, Skewness: {skew_new:.2f}")



# # Section C: Normal Distribution Application

mu = 65
sigma = 8
n_samples = 1000

#  1. Generate simulated scores
np.random.seed(42)
scores = np.random.normal(loc=mu, scale=sigma, size=n_samples)
plt.plot(scores,       linewidth=3, color='y')
plt.title("Normal Distribution Simulation")
plt.xlabel("Sample Index")
plt.ylabel("Score")
plt.show()
# 3. Calculate percentages above 80 and below 50
pct_above_80 = np.mean(scores > 80) * 100
pct_below_50 = np.mean(scores < 50) * 100

print(f"\n--- Normal Distribution Simulation ---")
print(f"Percentage scoring above 80: {pct_above_80:.2f}%")
print(f"Percentage scoring below 50: {pct_below_50:.2f}%")