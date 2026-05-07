import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    "Age": [25, 30, 35, np.nan, 45, 100, 28],
    "Salary": [25000, 30000, np.nan, 40000, 50000, 1000000, 27000],
    "Experience": [1, 3, 5, 2, np.nan, 30, 2]
}

df = pd.DataFrame(data)

print(" Dataset Info ")
print(df.info())

print("\nData Types ")
print(df.dtypes)

print("\n Summary Statistics ")
print(df.describe())

print("\n Missing Values")
print(df.isnull().sum())

df = df.fillna(df.mean())

print("\n After Filling Missing Values ")
print(df)

Q1 = df.quantile(0.25)
Q3 = df.quantile(0.75)

IQR = Q3 - Q1

df_clean = df[~((df < (Q1 - 1.5 * IQR)) | (df > (Q3 + 1.5 * IQR))).any(axis=1)]

print("\n Cleaned Dataset (Outliers Removed)")
print(df_clean)

# Histogram
plt.figure()
plt.hist(df["Age"])
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()

# Scatter Plot
plt.figure()
plt.scatter(df["Age"], df["Salary"])
plt.title("Age vs Salary")
plt.xlabel("Age")
plt.ylabel("Salary")
plt.show()

# Boxplot
plt.figure()
df.boxplot()
plt.title("Boxplot for Outlier Detection")
plt.show()