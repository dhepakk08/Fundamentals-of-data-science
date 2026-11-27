# Lab 39
import pandas as pd,matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
d=pd.read_csv("customer_features.csv"); f=["total_spent","items_purchased"]; k=int(input("k clusters: ")); d["cluster"]=KMeans(n_clusters=k,random_state=42,n_init=10).fit_predict(StandardScaler().fit_transform(d[f])); print(d.groupby("cluster")[f].mean())
for c,g in d.groupby("cluster"): plt.scatter(g.total_spent,g.items_purchased,label=f"Cluster {c}")
plt.xlabel("Spend"); plt.ylabel("Items purchased"); plt.legend(); plt.show()
