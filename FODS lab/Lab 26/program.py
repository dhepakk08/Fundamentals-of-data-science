# Lab 26
import pandas as pd
from sklearn.linear_model import LinearRegression
d=pd.read_csv("housing.csv"); f=["area","bedrooms","bathrooms","stories","parking"]; d=d.dropna(subset=f+["price"]); m=LinearRegression().fit(d[f],d.price); v=[float(input(x+": ")) for x in f]; print("Predicted house price:",m.predict(pd.DataFrame([v],columns=f))[0])
