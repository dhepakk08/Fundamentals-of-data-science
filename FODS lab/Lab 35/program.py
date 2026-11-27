# Lab 35
import pandas as pd,matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
d=pd.read_csv("customer_features.csv"); f=["total_spent","visit_frequency"]; k=int(input("k: ")); d["segment"]=KMeans(n_clusters=k,random_state=42,n_init=10).fit_predict(StandardScaler().fit_transform(d[f])); print(d.groupby("segment")[f].mean()); plt.scatter(d.total_spent,d.visit_frequency,c=d.segment); plt.xlabel("Spend"); plt.ylabel("Visit frequency"); plt.show()
