# Lab 21
import pandas as pd,numpy as np
from scipy.stats import t
d=pd.read_csv("rare_elements.csv"); x=d.concentration.dropna().to_numpy(); n=int(input(f"Sample size 1-{len(x)}: ")); conf=float(input("Confidence %: "))/100; precision=float(input("Desired margin of error: "))
s=np.random.default_rng(21).choice(x,n,replace=False); mean=s.mean(); margin=t.ppf((1+conf)/2,n-1)*s.std(ddof=1)/np.sqrt(n)
print("Point estimate",mean,"CI",mean-margin,mean+margin,"ppm; approx sample size for precision",int(np.ceil((1.96*s.std(ddof=1)/precision)**2)))
