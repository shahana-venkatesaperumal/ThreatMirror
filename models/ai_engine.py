def ai_recommendation(attack):

    recommendations = {

        "SSH Brute Force": {
            "prediction": "Multiple unauthorized login attempts detected",
            "severity": "High",
            "confidence": "94%",
            "action": "Enable MFA, block suspicious IPs, disable root SSH login and monitor authentication logs.",
            "priority": "P1 - High",
            "mitre": "T1110 - Brute Force",
            "detection": "Authentication Log Analysis",
            "response_time": "5 Minutes",
            "security_score": "78%",
            "analyst_note": "Repeated failed SSH logins indicate an active brute-force attack. Immediate mitigation is recommended."
        },

        "SQL Injection": {
            "prediction": "Possible database injection attack detected",
            "severity": "High",
            "confidence": "91%",
            "action": "Enable WAF, use prepared statements and validate all user input.",
            "priority": "P1 - High",
            "mitre": "T1190 - Exploit Public Facing Application",
            "detection": "Web Application Firewall",
            "response_time": "10 Minutes",
            "security_score": "74%",
            "analyst_note": "Malicious SQL patterns detected in incoming requests."
        },

        "DDoS": {
            "prediction": "Abnormal traffic volume detected",
            "severity": "Critical",
            "confidence": "96%",
            "action": "Enable AWS Shield, apply rate limiting and scale infrastructure.",
            "priority": "P0 - Critical",
            "mitre": "T1498 - Network DoS",
            "detection": "Network Traffic Monitoring",
            "response_time": "Immediate",
            "security_score": "62%",
            "analyst_note": "Traffic exceeds baseline and may impact service availability."
        },

        "Port Scan": {
            "prediction": "Network reconnaissance activity detected",
            "severity": "Medium",
            "confidence": "88%",
            "action": "Close unused ports, review Security Groups and monitor incoming connections.",
            "priority": "P2 - Medium",
            "mitre": "T1046 - Network Service Discovery",
            "detection": "Firewall & IDS",
            "response_time": "30 Minutes",
            "security_score": "85%",
            "analyst_note": "Reconnaissance activity detected. Continue monitoring."
        },

        "Ransomware": {
            "prediction": "Potential ransomware behavior detected",
            "severity": "Critical",
            "confidence": "97%",
            "action": "Isolate affected systems, restore backups and perform malware analysis.",
            "priority": "P0 - Critical",
            "mitre": "T1486 - Data Encrypted for Impact",
            "detection": "Behavior Analysis",
            "response_time": "Immediate",
            "security_score": "48%",
            "analyst_note": "Encryption-like activity detected. Immediate containment required."
        }

    }

    return recommendations.get(
        attack,
        {
            "prediction": "Unknown threat detected",
            "severity": "Low",
            "confidence": "70%",
            "action": "Monitor activity and review logs.",
            "priority": "P3 - Low",
            "mitre": "Unknown",
            "detection": "System Logs",
            "response_time": "1 Hour",
            "security_score": "95%",
            "analyst_note": "No significant indicators detected."
        }
    )
