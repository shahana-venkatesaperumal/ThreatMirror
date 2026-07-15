from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from datetime import datetime
import os


def generate_pdf_report(data):

    os.makedirs("reports", exist_ok=True)

    filename = f"reports/ThreatMirror_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    elements = []

    # ----------------------------------------------------

    title = Paragraph(
        "<b><font size=20 color='darkblue'>ThreatMirror</font></b>",
        styles["Title"]
    )

    subtitle = Paragraph(
        "AI-Assisted Cyber Defense Recommendation System",
        styles["Heading2"]
    )

    elements.append(title)
    elements.append(subtitle)
    elements.append(Spacer(1, 20))

    # ----------------------------------------------------

    elements.append(
        Paragraph(
            f"<b>Generated:</b> {datetime.now()}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    # ----------------------------------------------------

    table_data = [

        ["Attack Type", data["attack_type"]],

        ["Threat Level", data["threat_level"]],

        ["Risk Score", str(data["risk_score"]) + "%"],

        ["Incident Status", data["incident_status"]],

        ["AI Prediction", data["ai_prediction"]],

        ["AI Severity", data["severity"]],

        ["Confidence", data["confidence"]],

        ["AI Recommendation", data["recommendation"]]

    ]

    table = Table(table_data, colWidths=[170, 300])

    table.setStyle(

        TableStyle([

            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),

            ("TEXTCOLOR", (0, 0), (-1, -1), colors.black),

            ("GRID", (0, 0), (-1, -1), 1, colors.grey),

            ("BACKGROUND", (0, 0), (0, -1), colors.lightgrey),

            ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),

        ])

    )

    elements.append(table)

    elements.append(Spacer(1, 20))

    # ----------------------------------------------------

    elements.append(
        Paragraph(
            "<b>AWS Resource Status</b>",
            styles["Heading2"]
        )
    )

    aws = data["aws"]

    aws_table = [

        ["Service", "Status"],

        ["EC2", aws["EC2"]],

        ["CloudTrail", aws["CloudTrail"]],

        ["GuardDuty", aws["GuardDuty"]],

        ["IAM", aws["IAM"]],

        ["Security Group", aws["SecurityGroup"]],

        ["S3", aws["S3"]],

        ["CloudWatch", aws["CloudWatch"]],

        ["AWS Shield", aws["AWS Shield"]]

    ]

    table2 = Table(aws_table)

    table2.setStyle(

        TableStyle([

            ("GRID", (0, 0), (-1, -1), 1, colors.grey),

            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),

            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

            ("BACKGROUND", (0, 1), (0, -1), colors.lightgrey)

        ])

    )

    elements.append(table2)

    elements.append(Spacer(1, 25))

    elements.append(

        Paragraph(

            "<b>ThreatMirror Recommendation</b><br/><br/>"
            "The detected cyber incident has been analyzed by the AI engine. "
            "Administrators should review the recommendations immediately and "
            "apply the suggested mitigation techniques.",

            styles["BodyText"]

        )

    )

    doc.build(elements)

    return filename
