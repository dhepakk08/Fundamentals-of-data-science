# Lab 40
import pandas as pd,matplotlib.pyplot as plt
d=pd.read_csv("soccer_players.csv"); print(d.nlargest(5,"goals")[["name","goals"]]); print(d.nlargest(5,"weekly_salary")[["name","weekly_salary"]]); avg=d.age.mean(); print("Average age",avg); print(d.loc[d.age>avg,"name"].to_list()); d.position.value_counts().plot.bar(); plt.xlabel("Position"); plt.ylabel("Players"); plt.show()
