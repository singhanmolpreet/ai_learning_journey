#The Challenge: Write a script that loops through the patient_vitals list and prints the names of only the patients who are "High Risk."

patient_vitals = [
    {"name": "Patient A", "hr": 85},
    {"name": "Patient B", "hr": 105},
    {"name": "Patient C", "hr": 120},
    {"name": "Patient D", "hr": 60}
]
high_risk_patients=[]
# Write your loop and conditional logic here:
for patient in patient_vitals:
    if patient["hr"]>100:
        high_risk_patients.append(patient)

for patient in high_risk_patients:
    print(patient)