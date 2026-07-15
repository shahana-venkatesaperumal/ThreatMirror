import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_RECEIVER = os.getenv("ALERT_RECEIVER")


def send_email(attack_type, threat_level, risk_score, source_ip, recommendation):

    try:

        subject = f"🚨 ThreatMirror Alert - {attack_type}"

        body = f"""
ThreatMirror Security Alert

Attack Type   : {attack_type}
Threat Level  : {threat_level}
Risk Score    : {risk_score}
Source IP     : {source_ip}

Recommendation:
{recommendation}

This alert was generated automatically by ThreatMirror.
"""

        message = MIMEMultipart()

        message["From"] = EMAIL_ADDRESS
        message["To"] = EMAIL_RECEIVER
        message["Subject"] = subject

        message.attach(MIMEText(body, "plain"))

        server = smtplib.SMTP("smtp.gmail.com", 587)

        server.starttls()

        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

        server.send_message(message)

        server.quit()

        print("📧 Email Alert Sent Successfully")

    except Exception as e:

        print("Email Error:", e)
if __name__ == "__main__":
    send_email(
        "SSH Brute Force",
        "High",
         78,
        "192.168.1.100",
        "Block suspicious IP and review SSH logs"
    )
