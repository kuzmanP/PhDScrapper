import smtplib
from email.mime.text import MIMEText
import os

def send_email(results):
    sender = os.environ.get("EMAIL_USER")
    password = os.environ.get("EMAIL_PASS")
    recipient = os.environ.get("EMAIL_TO")

    if not sender or not password or not recipient:
        raise ValueError("Missing EMAIL_USER, EMAIL_PASS or EMAIL_TO environment variable")

    body = "Latest CS PhD scholarships:\n\n" + "\n".join(results)
    msg = MIMEText(body)
    msg["Subject"] = "CS PhD Scholarships Update"
    msg["From"] = sender
    msg["To"] = recipient

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender, password)
        server.sendmail(sender, recipient, msg.as_string())
