# Lab 36
import pandas as pd,matplotlib.pyplot as plt
d=pd.read_csv("stock_prices.csv",parse_dates=["date"]).sort_values("date"); d.close=pd.to_numeric(d.close,errors="coerce"); d=d.dropna(subset=["close"]); d["return_pct"]=d.close.pct_change()*100; print("Mean",d.close.mean(),"SD",d.close.std(),"Range",d.close.max()-d.close.min(),"Daily return SD %",d.return_pct.std()); plt.plot(d.date,d.close); plt.xlabel("Date"); plt.ylabel("Closing price"); plt.show()
