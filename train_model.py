import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

data = pd.DataFrame({
    "heart_rate": np.random.normal(80,10,1000),
    "spo2": np.random.normal(97,2,1000),
    "temperature": np.random.normal(37,0.5,1000),
    "bp": np.random.normal(120,10,1000)
})

model = IsolationForest(contamination=0.05)
model.fit(data)

joblib.dump(model,"anomaly_model.pkl")

print("Model trained successfully")