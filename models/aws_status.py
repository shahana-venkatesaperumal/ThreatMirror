import random

def aws_status():

    services = {

        "EC2": random.choice([
            "🟢 Running",
            "🟢 Healthy"
        ]),

        "CloudTrail": random.choice([
            "🟢 Enabled",
            "🟢 Logging"
        ]),

        "GuardDuty": random.choice([
            "🟢 Active",
            "🟢 Monitoring"
        ]),

        "IAM": random.choice([
            "🟢 Healthy",
            "🟢 Secure"
        ]),

        "SecurityGroup": random.choice([
            "🟢 Protected",
            "🟢 Configured"
        ]),

        "S3": random.choice([
            "🟢 Secure",
            "🟢 Bucket Protected"
        ]),

        "CloudWatch": random.choice([
            "🟢 Monitoring",
            "🟢 Active"
        ]),

        "AWS Shield": random.choice([
            "🟢 Enabled",
            "🟢 Protecting"
        ])

    }

    return services
