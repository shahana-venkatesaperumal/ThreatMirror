import random

attacks = {

    "SSH Brute Force": {
        "threat_level": "High",
        "risk_score": 78,
        "incident_status": "Blocked",
        "recommendation": "Enable MFA, rotate SSH keys, restrict SSH access.",
        "logs": [
            "Multiple failed SSH login attempts",
            "Brute-force attack detected",
            "Source IP blocked",
            "Firewall updated",
            "Administrator notified"
        ]
    },

    "SQL Injection": {
        "threat_level": "Critical",
        "risk_score": 92,
        "incident_status": "Blocked",
        "recommendation": "Validate inputs, use parameterized queries, enable WAF.",
        "logs": [
            "Malicious SQL query detected",
            "WAF blocked payload",
            "Database protected",
            "Incident logged",
            "Admin notified"
        ]
    },

    "DDoS": {
        "threat_level": "Critical",
        "risk_score": 96,
        "incident_status": "Mitigated",
        "recommendation": "Enable AWS Shield, Auto Scaling, CloudFront.",
        "logs": [
            "High traffic detected",
            "AWS Shield activated",
            "Traffic filtered",
            "Scaling resources",
            "Attack mitigated"
        ]
    },

    "Port Scan": {
        "threat_level": "Medium",
        "risk_score": 45,
        "incident_status": "Monitoring",
        "recommendation": "Close unused ports and review firewall rules.",
        "logs": [
            "Port scan detected",
            "Scanning IP recorded",
            "Firewall checked",
            "Security team notified",
            "Monitoring enabled"
        ]
    },

    "Ransomware": {
        "threat_level": "Critical",
        "risk_score": 98,
        "incident_status": "Contained",
        "recommendation": "Isolate infected system, restore backups, rotate credentials.",
        "logs": [
            "Encryption activity detected",
            "System isolated",
            "Backups verified",
            "Malware removed",
            "Recovery started"
        ]
    },

    "Phishing": {
        "threat_level": "Medium",
        "risk_score": 60,
        "incident_status": "Blocked",
        "recommendation": "Enable email filtering and user awareness training.",
        "logs": [
            "Suspicious email detected",
            "Sender blocked",
            "Attachment quarantined",
            "User notified",
            "Threat logged"
        ]
    },

    "Malware": {
        "threat_level": "High",
        "risk_score": 84,
        "incident_status": "Removed",
        "recommendation": "Run antivirus scan and isolate affected systems.",
        "logs": [
            "Malware signature detected",
            "File quarantined",
            "System scanned",
            "Threat removed",
            "Report generated"
        ]
    },

    "Normal Traffic": {
        "threat_level": "Low",
        "risk_score": 12,
        "incident_status": "Safe",
        "recommendation": "System is operating normally.",
        "logs": [
            "No threats detected",
            "Firewall active",
            "Monitoring enabled",
            "All services running",
            "System healthy"
        ]
    }
}


def simulate_attack(attack_name=None):
    """
    If attack_name is provided -> return that attack.
    If attack_name is None or 'AUTO' -> randomly simulate one.
    """

    if attack_name is None or attack_name == "AUTO":
        attack_name = random.choice(list(attacks.keys()))

    result = attacks.get(attack_name, attacks["Normal Traffic"]).copy()
    result["attack_name"] = attack_name

    return result
