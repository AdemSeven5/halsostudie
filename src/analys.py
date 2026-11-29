def berakna_statistik(data):
    """Beräkna medelvärde, median, min och max för hälsovariabler."""
    kolumner = [
        "age",
        "weight",
        "height",
        "systolic_bp",
        "cholesterol"
    ]

    statistik = data[kolumner].agg(["mean", "median", "min", "max"])

    return statistik.round(2)

class HealthAnalyzer:
    """Samla hälsodata och beräkna statistik."""

    def __init__(self, data):
        """Spara tabellen som ska analyseras."""
        self.data = data

    def statistik(self):
        """Returnera beskrivande statistik för hälsovariablerna."""
        return berakna_statistik(self.data)