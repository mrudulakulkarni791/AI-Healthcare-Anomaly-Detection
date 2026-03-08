import joblib
import numpy as np
import psycopg2
from generate_data import generate_vitals

model = joblib.load("anomaly_model.pkl")

conn = psycopg2.connect(
    database="healthcare",
    user="postgres",
    password="@2026",
    host="localhost",
    port="5432"
)

cursor = conn.cursor()

for i in range(20):

    vitals = generate_vitals()

    X = np.array([[vitals["heart_rate"],vitals["spo2"],vitals["temperature"],vitals["bp"]]])

    prediction = model.predict(X)

    severity = "NORMAL"

    if prediction[0] == -1:
        severity = "ANOMALY"

    cursor.execute(
    "INSERT INTO anomalies (heart_rate,spo2,temp,bp,severity) VALUES (%s,%s,%s,%s,%s)",
    (vitals["heart_rate"],vitals["spo2"],vitals["temperature"],vitals["bp"],severity)
    )

    conn.commit()

    print(vitals,severity)