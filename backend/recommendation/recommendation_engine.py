class RecommendationEngine:
    """
    Generates business recommendations based on the detected event
    and calculated risk.
    """

    def generate(self, event, risk):

        recommendations = []

        score = risk["risk_score"]
        route = event.get("route", "")
        commodity = event.get("commodity", "")

        if score >= 80:
            recommendations.append(
                "Activate emergency procurement strategy."
            )

        if route == "Strait of Hormuz":
            recommendations.append(
                "Shift shipments through alternative routes where possible."
            )

        if commodity in ["Crude Oil", "Oil"]:
            recommendations.append(
                "Increase crude oil inventory."
            )

        if score >= 60:
            recommendations.append(
                "Diversify suppliers to reduce dependency."
            )

        if not recommendations:
            recommendations.append(
                "Continue normal monitoring."
            )

        return recommendations