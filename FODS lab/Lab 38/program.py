# Lab 38
import pandas as pd
d=pd.read_csv("city_temperatures.csv"); d.temperature_f=pd.to_numeric(d.temperature_f,errors="coerce"); d.loc[d.temperature_f.eq(-99),"temperature_f"]=float("nan"); s=d.groupby("city").temperature_f.agg(["mean","std","min","max"]).dropna(); s["range"]=s["max"]-s["min"]; print(s); print("Highest range",s["range"].idxmax(),"Most consistent",s["std"].idxmin())
