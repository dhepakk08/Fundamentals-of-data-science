# Lab 22
import pandas as pd
from scipy.stats import t
d=pd.read_csv("customer_reviews.csv"); print(d.category.unique()); c=input("Category, or blank for all: ").strip()
if c:d=d[d.category.str.casefold()==c.casefold()]
x=d.rating.dropna().astype(float); conf=float(input("Confidence % [95]: ") or 95)/100; m=t.ppf((1+conf)/2,len(x)-1)*x.std(ddof=1)/len(x)**.5
print("n",len(x),"mean",x.mean(),"CI",x.mean()-m,x.mean()+m)
