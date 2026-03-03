def assess_risk(treatment):
    score = 0
    reasons = []

    if treatment["data_type"] == "sensitive":
        score += 2
        reasons.append("Sensitive data involved")

    if treatment["data_volume"] == "high":
        score += 2
        reasons.append("High volume of data")

    if treatment["data_subjects"] == "employees":
        score += 1
        reasons.append("Employee data processed")

    if treatment["third_party"]:
        score += 1
        reasons.append("Third-party processor involved")

    if not reasons:
        reasons.append("No major risk factors identified.")

    if score >= 5:
        risk_level = "HIGH"
        dpia_required = True
        recommendation = "Conduct DPIA and review subcontractor contracts."
    elif score >= 3:
        risk_level = "MEDIUM"
        dpia_required = False
        recommendation = "Implement additional security controls and monitor regularly."
    else:
        risk_level = "LOW"
        dpia_required = False
        recommendation = "Maintain standard compliance monitoring."

    return risk_level, dpia_required, reasons, recommendation