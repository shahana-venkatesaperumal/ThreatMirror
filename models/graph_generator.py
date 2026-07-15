import random
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


def generate_graph():

    attacks = [random.randint(1, 10) for _ in range(7)]

    hours = [
        "10 AM",
        "11 AM",
        "12 PM",
        "1 PM",
        "2 PM",
        "3 PM",
        "4 PM"
    ]

    plt.figure(figsize=(8,4))

    plt.plot(hours, attacks, marker="o", linewidth=2)

    plt.title("Threat Activity Timeline")

    plt.xlabel("Time")

    plt.ylabel("Attack Count")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig("static/threat_graph.png")

    plt.close()

    return "threat_graph.png"
