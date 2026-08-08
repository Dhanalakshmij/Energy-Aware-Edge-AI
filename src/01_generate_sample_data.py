import numpy as np, pandas as pd
rng=np.random.default_rng(42)
n=300
df=pd.DataFrame({
    "sensor_a":rng.normal(50,5,n),
    "sensor_b":rng.normal(48,7,n),
    "sensor_c":rng.normal(52,4,n),
    "temperature":rng.normal(30,3,n),
    "vibration":rng.normal(.4,.1,n),
    "power":rng.normal(100,12,n)
})
df.to_csv("data/sample.csv",index=False)
print(df.head())
