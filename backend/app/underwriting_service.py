RISK_KEYWORDS = {
    "diabetes": 3,
    "hypertension": 2,
    "heart disease": 4,
    "cancer": 5,
    "stroke": 5,
    "smoker": 3,
    "smoking": 3,
    "surgery": 2,
    "asthma": 2
}



def analyze_risk(
    text
):

    text = text.lower()

    risk_score = 0

    risk_factors = []

    for keyword, score in RISK_KEYWORDS.items():

        if keyword in text:

            risk_score += score

            risk_factors.append(
                keyword
            )

    if risk_score >= 8:

        risk_level = "HIGH"

        recommendation = (
            "Manual Review Required"
        )

    elif risk_score >= 4:

        risk_level = "MEDIUM"

        recommendation = (
            "Additional Verification Recommended"
        )

    else:

        risk_level = "LOW"

        recommendation = (
            "Eligible For Automated Processing"
        )

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
        "risk_factors": risk_factors,
        "recommendation": recommendation
    }