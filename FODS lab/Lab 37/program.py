# Lab 37
import pandas as pd,matplotlib.pyplot as plt
from scipy.stats import pearsonr,spearmanr,linregress
d=pd.read_csv("study_scores.csv").dropna(); r,p=pearsonr(d.study_hours,d.exam_score); rho,sp=spearmanr(d.study_hours,d.exam_score); fit=linregress(d.study_hours,d.exam_score); print("Pearson r",r,"p",p,"Spearman rho",rho,"p",sp); plt.scatter(d.study_hours,d.exam_score); xx=sorted(d.study_hours); plt.plot(xx,[fit.intercept+fit.slope*x for x in xx],color="red"); plt.xlabel("Study hours"); plt.ylabel("Score"); plt.show()
