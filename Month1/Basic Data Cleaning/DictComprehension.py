# Problem: Use a dictionary comprehension to map patient names to their triage status 
# using the analyze_patient function.

patient_list = [
    {"name": "Patient A", "hr": 85},
    {"name": "Patient B", "hr": 105},
    {"name": "Patient C", "hr": None},
    {"name": "Patient D", "hr": 45}
]

def analyze_patient(patient_dict):
    if patient_dict["hr"] is None:
        return "Missing Data"
    elif patient_dict["hr"] >= 100:
        return "High Risk"
    elif 60 <= patient_dict["hr"] < 100:
        return "Normal"
    else: 
        return "Bradycardia"

# Write your dictionary comprehension here:
triage_results = {patient_dict["name"]: analyze_patient(patient_dict) for patient_dict in patient_list}