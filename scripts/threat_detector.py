import random
import datetime


def detect_threat():

    threats = [
        "Brute Force Attack",
        "Port Scanning",
        "Suspicious Login",
        "Malware Activity"
    ]

    threat=random.choice(threats)

    level=random.choice([
        "Low",
        "Medium",
        "High"
    ])

    return {
        "time":datetime.datetime.now(),
        "threat":threat,
        "level":level
    }


if __name__=="__main__":
    print(detect_threat())
