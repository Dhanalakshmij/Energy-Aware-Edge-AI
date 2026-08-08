import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
df=pd.read_csv("data/sample.csv")
df["target"]=0.4*df.sensor_a+0.35*df.sensor_b+0.25*df.sensor_c
X=df.drop(columns="target"); y=df.target
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42)
m=RandomForestRegressor(n_estimators=120,random_state=42).fit(Xtr,ytr)
p=m.predict(Xte)
print("Baseline MAE:",mean_absolute_error(yte,p))
