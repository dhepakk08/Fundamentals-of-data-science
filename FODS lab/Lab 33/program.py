# Lab 33
import pandas as pd,numpy as np,matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
d=pd.read_csv("car_prices.csv"); f=["engine_size_l","horsepower","fuel_efficiency_mpg"]; a,b,c,e=train_test_split(d[f],d.price,test_size=.2,random_state=42); m=LinearRegression().fit(a,c); p=m.predict(b); print("R2",r2_score(e,p),"MAE",mean_absolute_error(e,p),"RMSE",np.sqrt(mean_squared_error(e,p))); z=StandardScaler().fit_transform(d[f]); w=LinearRegression().fit(z,d.price); imp=pd.Series(abs(w.coef_),index=f).sort_values(); print("Absolute standardized coefficients",imp); imp.plot.barh(); plt.show()
