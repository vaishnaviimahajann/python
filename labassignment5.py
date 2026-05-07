import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

data = {
    "Income": [15, 20, 25, 30, 40, 50, 60, 70, 80, 90],
    "Spending": [10, 15, 20, 25, 30, 40, 50, 60, 70, 80]
}

df = pd.DataFrame(data)

X = df[["Income", "Spending"]]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

wcss = []

for i in range(1, 6):
    kmeans = KMeans(n_clusters=i, random_state=42)
    kmeans.fit(X_scaled)
    wcss.append(kmeans.inertia_)

plt.plot(range(1, 6), wcss)
plt.xlabel("Number of Clusters")
plt.ylabel("WCSS")
plt.show()

kmeans = KMeans(n_clusters=3, random_state=42)

df["Cluster"] = kmeans.fit_predict(X_scaled)

print(df)

print("\nCluster Labels:")
print(df["Cluster"])

plt.scatter(df["Income"], df["Spending"], c=df["Cluster"])

plt.scatter(
    kmeans.cluster_centers_[:, 0],
    kmeans.cluster_centers_[:, 1]
)

plt.xlabel("Income")
plt.ylabel("Spending")

plt.show()