#Missing value
patient_vitals = [
    {"name": "Patient A", "hr": 85},
    {"name": "Patient B", "hr": 105},
    {"name": "Patient E", "hr": None} # Missing data!
]

high_risk_patients = []

for patient in patient_vitals:
    # Add a check here to ensure 'hr' is not None before comparing
    if patient["hr"]!=None and patient["hr"] > 100: 
        high_risk_patients.append(patient)