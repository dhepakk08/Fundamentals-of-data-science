# Lab 29
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score
d=pd.read_csv("ab_test.csv"); print(list(d.columns)); target=input("Target [converted]: ").strip() or "converted"; f=[x.strip() for x in input("Features [age,pages_viewed,session_duration_seconds,device,traffic_source]: ").split(",") if x.strip()]; X=d[f]; y=d[target].astype(int); nums=X.select_dtypes(include="number").columns.tolist(); cats=[x for x in f if x not in nums]
prep=ColumnTransformer([("n",make_pipeline(SimpleImputer(strategy="median"),StandardScaler()),nums),("c",make_pipeline(SimpleImputer(strategy="most_frequent"),OneHotEncoder(handle_unknown="ignore")),cats)]); a,b,c,e=train_test_split(X,y,test_size=.25,random_state=42,stratify=y); m=make_pipeline(prep,LogisticRegression(max_iter=1000)).fit(a,c); p=m.predict(b); print("Accuracy",accuracy_score(e,p),"Precision",precision_score(e,p,zero_division=0),"Recall",recall_score(e,p,zero_division=0),"F1",f1_score(e,p,zero_division=0))
