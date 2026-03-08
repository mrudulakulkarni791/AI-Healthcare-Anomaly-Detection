from flask import Flask, render_template, request
import psycopg2
import numpy as np
import joblib

app = Flask(__name__)

model = joblib.load("anomaly_model.pkl")

conn = psycopg2.connect(
    database="healthcare",
    user="postgres",
    password="@2026",
    host="localhost",
    port="5432"
)

@app.route("/", methods=["GET","POST"])
def dashboard():

    result=None

    if request.method=="POST":

        pid=request.form["pid"]
        name=request.form["name"]
        heart=float(request.form["heart"])
        spo2=float(request.form["spo2"])
        temp=float(request.form["temp"])
        bp=float(request.form["bp"])

        X=np.array([[heart,spo2,temp,bp]])

        pred=model.predict(X)

        if pred[0]==-1:
            result="⚠ ANOMALY DETECTED"
        else:
            result="✅ NORMAL"

        cursor=conn.cursor()

        cursor.execute("""
        INSERT INTO patient_data
        (patient_id,patient_name,heart_rate,spo2,temp,bp,severity)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """,(pid,name,heart,spo2,temp,bp,result))

        conn.commit()

    cursor=conn.cursor()
    cursor.execute("SELECT patient_name,heart_rate,spo2,temp,bp,severity FROM patient_data ORDER BY id DESC")

    rows=cursor.fetchall()

    return render_template("index.html",rows=rows,result=result)

if __name__=="__main__":
    app.run(debug=True)