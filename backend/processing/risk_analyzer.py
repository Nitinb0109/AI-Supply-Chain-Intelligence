class RiskAnalyzer:
    """
    Calculates a simple risk score from an extracted event.
    """

    def __init__(self):
        self.route_weights = {
            "Strait of Hormuz": 40,
            "Suez Canal": 35,
            "Red Sea": 30,
            "Bab el-Mandeb": 30
        }

        self.severity_weights = {
            "Low": 10,
            "Medium": 20,
            "High": 30,
            "Critical": 40
        }

        self.commodity_weights = {
            "Crude Oil": 20,
            "Oil": 20,
            "LNG": 15,
            "Natural Gas": 15
        }

    def analyze(self, event):

        score = 0

        score += self.route_weights.get(
            event.get("route", ""),
            0
        )

        score += self.severity_weights.get(
            event.get("severity", "Low"),
            0
        )

        score += self.commodity_weights.get(
            event.get("commodity", ""),
            0
        )

        score = min(score, 100)

        if score >= 80:
            level = "Critical"
        elif score >= 60:
            level = "High"
        elif score >= 40:
            level = "Medium"
        else:
            level = "Low"

        return {
            "risk_score": score,
            "risk_level": level
        }