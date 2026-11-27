# Lab 32
import pandas as pd,numpy as np,matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
d=pd.read_csv("housing.csv").dropna(); X=d[["area"]]; y=d.price; a,b,c,e=train_test_split(X,y,test_size=.2,random_state=42); m=LinearRegression().fit(a,c); p=m.predict(b); print("Correlation",d.area.corr(d.price),"R2",r2_score(e,p),"MAE",mean_absolute_error(e,p),"RMSE",np.sqrt(mean_squared_error(e,p))); plt.scatter(d.area,d.price); xx=np.linspace(d.area.min(),d.area.max(),100); plt.plot(xx,m.predict(pd.DataFrame({"area":xx})),color="red"); plt.xlabel("Area"); plt.ylabel("Price"); plt.show()
