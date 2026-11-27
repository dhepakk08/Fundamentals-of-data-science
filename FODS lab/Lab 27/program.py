# Lab 27
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score,classification_report
d=pd.read_csv("customer_churn.csv"); f=["usage_minutes","contract_months","monthly_charges","support_calls"]; a,b,c,e=train_test_split(d[f],d.churn,test_size=.2,random_state=42,stratify=d.churn); m=make_pipeline(StandardScaler(),LogisticRegression(max_iter=1000)).fit(a,c); print("Accuracy",accuracy_score(e,m.predict(b))); print(classification_report(e,m.predict(b))); v=[float(input(x+": ")) for x in f]; print("Churn" if m.predict(pd.DataFrame([v],columns=f))[0] else "No churn")
