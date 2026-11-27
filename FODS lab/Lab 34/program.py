# Lab 34
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score
d=pd.read_csv("treatment_outcomes.csv"); f=["age","gender","blood_pressure","cholesterol"]; prep=ColumnTransformer([("n",StandardScaler(),["age","blood_pressure","cholesterol"]),("g",OneHotEncoder(handle_unknown="ignore"),["gender"])]); a,b,c,e=train_test_split(d[f],d.outcome,test_size=.2,random_state=42,stratify=d.outcome); k=int(input("k: ")); m=make_pipeline(prep,KNeighborsClassifier(n_neighbors=k)).fit(a,c); p=m.predict(b); print("Accuracy",accuracy_score(e,p),"Precision",precision_score(e,p,pos_label="Good"),"Recall",recall_score(e,p,pos_label="Good"),"F1",f1_score(e,p,pos_label="Good")); print(pd.DataFrame({"actual":e.to_numpy()[:15],"predicted":p[:15]}))
