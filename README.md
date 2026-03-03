# RGPD Risk Audit Tool

## Description
RGPD Risk Audit Tool is a simple Python-based tool designed to simulate a GDPR compliance audit process.

The tool evaluates data processing activities, assigns a risk level, determines whether a DPIA (Data Protection Impact Assessment) is required, and provides contextual recommendations.

## Objectives
- Simulate a GDPR register of processing activities
- Implement a risk scoring logic
- Identify high-risk processing activities
- Provide structured compliance recommendations

## Technologies Used
- Python 3
- JSON
- Basic risk scoring logic

## How It Works
1. The tool loads processing activities from a JSON file.
2. Each activity is evaluated based on predefined risk factors:
   - Sensitive data
   - Data volume
   - Employee data
   - Third-party involvement
3. A risk score is calculated.
4. The tool determines:
   - Risk level (LOW / MEDIUM / HIGH)
   - DPIA requirement
   - Risk justification
   - Compliance recommendation

## How to Run

```bash
python main.py