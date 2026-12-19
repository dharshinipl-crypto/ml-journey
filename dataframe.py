import pandas as pd

df=pd.DataFrame({
        "model":['logistic regression','random forest','XGBoost'],
        "val_acc": [0.81,0.86,0.90],
        "latency_ms":[12,48,35 ]
})
print("shape:",df.shape)
print("\nval_acc column\n",df["val_acc"])
print("\nlatency less than 40 ms\n",df[df["latency_ms"]<40])
print('\nmodel and val_acc columns:\n',df[["model","val_acc"]])