# Lab 28
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
d=pd.read_csv("customer_features.csv"); f=["total_spent","visit_frequency","average_order_value"]; k=int(input("k segments: ")); m=make_pipeline(StandardScaler(),KMeans(n_clusters=k,random_state=42,n_init=10)).fit(d[f]); v=[float(input(x+": ")) for x in f]; print("Assigned segment",int(m.predict(pd.DataFrame([v],columns=f))[0]))
