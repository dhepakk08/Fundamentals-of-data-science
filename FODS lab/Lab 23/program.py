# Lab 23
import pandas as pd,matplotlib.pyplot as plt
from scipy.stats import ttest_ind
d=pd.read_csv("clinical_trial.csv"); a=d[d.group.str.lower()=="drug"].reduction.astype(float); b=d[d.group.str.lower()=="placebo"].reduction.astype(float); r=ttest_ind(a,b,equal_var=False)
print("Means",a.mean(),b.mean(),"Welch p-value",r.pvalue,"Significant at .05:",r.pvalue<.05); plt.boxplot([a,b],labels=["Drug","Placebo"]); plt.title(f"Drug vs placebo, p={r.pvalue:.3g}"); plt.ylabel("BP reduction"); plt.show()
