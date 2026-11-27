# Lab 30
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeRegressor,export_text
d=pd.read_csv("used_cars.csv"); f=["mileage","age_years","brand","engine_type"]; prep=ColumnTransformer([("cat",OneHotEncoder(handle_unknown="ignore"),["brand","engine_type"])],remainder="passthrough",verbose_feature_names_out=False); m=make_pipeline(prep,DecisionTreeRegressor(max_depth=5,random_state=42)).fit(d[f],d.price)
row={"mileage":float(input("Mileage: ")),"age_years":float(input("Age years: ")),"brand":input("Brand: "),"engine_type":input("Engine type: ")}; tree=m.named_steps["decisiontreeregressor"]; xt=prep.transform(pd.DataFrame([row])); print("Predicted price",m.predict(pd.DataFrame([row]))[0]); names=prep.get_feature_names_out().tolist(); path=tree.decision_path(xt).indices
for node in path:
    if tree.tree_.feature[node] >= 0:
        j=tree.tree_.feature[node]; cut=tree.tree_.threshold[node]; value=xt[0,j]; op="<=" if value<=cut else ">"; print(f"{names[j]} {op} {cut:.3f}")
print("Reached terminal leaf",int(tree.apply(xt)[0]))
