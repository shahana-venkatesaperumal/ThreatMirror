from flask import Flask, render_template, send_file
from database import create_database
from models.incident_logger import get_recent_incidents, get_latest_incident
from models.ai_engine import ai_recommendation
from models.aws_status import aws_status
from models.graph_generator import generate_graph
from scripts.report import generate_pdf_report

app = Flask(__name__)

create_database()

dashboard_data = {
    "server_status": "Running",
    "instance_name": "ThreatMirror-Server",
    "region": "ap-south-1",
    "os": "Ubuntu 24.04",
    "web_server": "Apache"
}


def build_dashboard():

    latest = get_latest_incident()

    if latest:
        attack_type, threat_level, risk_score, recommendation, incident_status, source_ip, action_taken = latest
    else:
        attack_type = "No Attack Detected"
        threat_level = "Low"
        risk_score = 0
        recommendation = "System operating normally."
        incident_status = "Monitoring"
        source_ip = "-"
        action_taken = "-"

    ai = ai_recommendation(attack_type)
    aws = aws_status()
    graph = generate_graph()

    data = dashboard_data.copy()

    data.update({

        # Incident Details
        "selected_attack": attack_type,
        "attack_type": attack_type,
        "threat_level": threat_level,
        "risk_score": risk_score,
        "recommendation": recommendation,
        "incident_status": incident_status,
        "source_ip": source_ip,
        "action_taken": action_taken,

        # AI Engine
        "ai_prediction": ai["prediction"],
        "ai_action": ai["action"],
        "severity": ai["severity"],
        "confidence": ai["confidence"],
        "priority": ai["priority"],
        "mitre": ai["mitre"],
        "detection": ai["detection"],
        "response_time": ai["response_time"],
        "security_score": ai["security_score"],
        "analyst_note": ai["analyst_note"],

        # AWS
        "aws": aws,

        # Graph
        "graph": graph,

        # Incident History
        "recent_incidents": get_recent_incidents()

    })

    return data


# ---------------- Dashboard ----------------

@app.route("/")
def home():

    return render_template(
        "index.html",
        data=build_dashboard()
    )


# ---------------- PDF Report ----------------

@app.route("/download-report", methods=["POST"])
def download_report():

    pdf = generate_pdf_report(build_dashboard())

    return send_file(pdf, as_attachment=True)


# ---------------- Threat Analysis ----------------

@app.route("/threat-analysis")
def threat_analysis():

    return render_template(
        "threat_analysis.html",
        data=build_dashboard()
    )


# ---------------- AI Engine ----------------

@app.route("/ai-engine")
def ai_engine_page():

    return render_template(
        "ai_engine.html",
        data=build_dashboard()
    )


# ---------------- Incident Report ----------------

@app.route("/incident-report")
def incident_report():

    return render_template(
        "incident_report.html",
        data=build_dashboard()
    )


# ---------------- AWS Status ----------------

@app.route("/aws-status")
def aws_status_page():

    return render_template(
        "aws_status.html",
        data=build_dashboard()
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
