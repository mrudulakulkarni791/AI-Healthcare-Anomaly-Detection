import smtplib
from email.mime.text import MIMEText

def send_email_alert(patient, severity):

    sender = "your_email@gmail.com"
    password = "your_app_password"
    receiver = "doctor@gmail.com"

    message = f"ALERT: {patient} has abnormal vitals. Severity: {severity}"

    msg = MIMEText(message)
    msg["Subject"] = "Healthcare AI Alert"
    msg["From"] = sender
    msg["To"] = receiver

    server = smtplib.SMTP_SSL("smtp.gmail.com",465)
    server.login(sender,password)
    server.sendmail(sender,receiver,msg.as_string())
    server.quit()