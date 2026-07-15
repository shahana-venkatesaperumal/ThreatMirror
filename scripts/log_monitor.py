import os
import re
import sys
import time
from datetime import datetime

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from models.incident_logger import log_incident
from scripts.send_email import send_email

SSH_LOG = "/var/log/auth.log"
WEB_LOG = "/var/log/apache2/access.log"

processed = set()
last_email_sent = {}
EMAIL_COOLDOWN = 300  # 300 seconds = 5 minutes

def print_alert(attack, ip, level, score):
    print("\n" + "=" * 60)
    print("🚨 THREAT DETECTED")
    print("=" * 60)
    print("Time        :", datetime.now())
    print("Attack Type :", attack)
    print("Threat Level:", level)
    print("Source IP   :", ip)
    print("Risk Score  :", score)
    print("=" * 60)


def save_incident(attack, level, score, recommendation, status, ip):

    # Save incident to database
    log_incident(
        attack,
        level,
        score,
        recommendation,
        status,
        ip,
        "Monitoring"
    )

    current_time = time.time()

    # Send email only if cooldown has expired
    if (
        ip not in last_email_sent
        or current_time - last_email_sent[ip] > EMAIL_COOLDOWN
    ):

        send_email(
            attack,
            level,
            score,
            ip,
            recommendation
        )

        last_email_sent[ip] = current_time

def monitor_ssh(line):

    if line in processed:
        return

    if (
        "Failed password" in line
        or "Invalid user" in line
        or "Failed publickey" in line
    ):

        processed.add(line)

        ip_match = re.search(r'from (\d+\.\d+\.\d+\.\d+)', line)

        ip = ip_match.group(1) if ip_match else "Unknown"

        save_incident(
            "SSH Brute Force",
            "High",
            90,
            "Block IP, Enable MFA, Review SSH logs",
            "Detected",
            ip
        )

        print_alert(
            "SSH Brute Force",
            ip,
            "High",
            90
        )


def monitor_web(line):

    if line in processed:
        return

    lower = line.lower()

    ip_match = re.match(r'(\d+\.\d+\.\d+\.\d+)', line)
    ip = ip_match.group(1) if ip_match else "Unknown"

    # ---------------- SQL Injection ----------------

    sql_patterns = [
        "union",
        "union%20select",
        "select",
        "select%20",
        "' or 1=1",
        "%27%20or%201%3d1",
        "information_schema",
        "drop table",
        "insert into",
        "delete from",
        "sleep(",
        "benchmark(",
        "or+1=1"
    ]

    for pattern in sql_patterns:

        if pattern in lower:

            processed.add(line)

            save_incident(
                "SQL Injection",
                "Critical",
                95,
                "Block IP immediately, inspect Apache logs.",
                "Detected",
                ip
            )

            print_alert(
                "SQL Injection",
                ip,
                "Critical",
                95
            )

            return

    # ---------------- Web Recon ----------------

    recon_patterns = [
        "/admin",
        "/admin/init",
        "/.env",
        "wp-admin",
        "phpmyadmin",
        "/manager/html",
        "/config",
        "/backup",
        "/shell",
        "/cgi-bin"
    ]

    for pattern in recon_patterns:

        if pattern in lower:

            processed.add(line)

            save_incident(
                "Web Reconnaissance",
                "Medium",
                65,
                "Review Apache access logs and block suspicious IP.",
                "Detected",
                ip
            )

            print_alert(
                "Web Reconnaissance",
                ip,
                "Medium",
                65
            )

            return


def monitor():

    print("=" * 60)
    print("ThreatMirror Multi-Attack Monitor Started")
    print("=" * 60)
    print("Monitoring SSH Log    :", SSH_LOG)
    print("Monitoring Apache Log :", WEB_LOG)
    print("=" * 60)

    with open(SSH_LOG, "r") as ssh, open(WEB_LOG, "r") as web:

        ssh.seek(0, os.SEEK_END)
        web.seek(0, os.SEEK_END)

        while True:

            ssh_line = ssh.readline()
            if ssh_line:
                monitor_ssh(ssh_line)

            web_line = web.readline()
            if web_line:
                monitor_web(web_line)

            time.sleep(0.5)


if __name__ == "__main__":
    monitor()
