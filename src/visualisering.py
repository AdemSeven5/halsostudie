import matplotlib.pyplot as plt


def rita_blodtryck(data):
    """Visa ett histogram över deltagarnas övertryck."""
    plt.figure(figsize=(8, 5))

    plt.hist(data["systolic_bp"], bins=15, edgecolor="black")

    plt.title("Fördelning av deltagarnas övertryck")
    plt.xlabel("Övertryck (mmHg)")
    plt.ylabel("Antal deltagare")

    plt.tight_layout()
    plt.show()