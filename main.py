import json
from risk_engine import assess_risk

# Charger les données
with open("sample_data.json", "r") as file:
    treatments = json.load(file)

print("RGPD Risk Assessment Report")
print("----------------------------------")

for treatment in treatments:
    risk_level, dpia_required, reasons, recommendation = assess_risk(treatment)

    print(f"Treatment: {treatment['name']}")
    print(f"Risk Level: {risk_level}")
    print(f"DPIA Required: {'YES' if dpia_required else 'NO'}")

    print("Reasons:")
    for reason in reasons:
        print(f" - {reason}")

    print(f"Recommendation: {recommendation}")
    print("----------------------------------")