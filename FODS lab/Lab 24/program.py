# Lab 24
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
d=pd.read_csv("medical_condition.csv"); f=["age","glucose","bmi","systolic_bp"]; a,b,c,e=train_test_split(d[f],d.condition,test_size=.2,random_state=42,stratify=d.condition); k=int(input("k neighbors: ")); m=make_pipeline(StandardScaler(),KNeighborsClassifier(n_neighbors=k)).fit(a,c); v=[float(input(x+": ")) for x in f]; print("Predicted condition class",int(m.predict(pd.DataFrame([v],columns=f))[0]),"(synthetic practice data)")
