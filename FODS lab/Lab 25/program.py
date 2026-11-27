# Lab 25
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
d=load_iris(); m=DecisionTreeClassifier(random_state=42).fit(d.data,d.target); v=[float(input(x+": ")) for x in ["sepal length cm","sepal width cm","petal length cm","petal width cm"]]; print("Predicted species:",d.target_names[m.predict([v])[0]])
