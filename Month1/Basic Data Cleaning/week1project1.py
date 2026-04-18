'''The Task: You are given a list of dictionaries, where each dictionary represents a patient's raw hourly vitals. You must process the entire ward.
Clean the data: For every patient, remove any heart rate readings outside the range of 40–200 BPM.
Calculate: Find the average heart rate of the cleaned data for each patient.
Categorize: Add a "status" key to each patient:
"Stable" (60-100 BPM)
"Warning" (all other valid rates)
Final Summary: Create a new list called ward_report containing only the final structured dictionaries.'''

# Problem Statement: Build a Patient Risk Dashboard for the Ward.
def patient_status(avg_hr):
    if 60<=avg_hr<=100:
        return "Stable"
    else:
        return "Warning"
    
def clean_dict(patient_dict):
    cleaned_vitals=[]
    for hr in patient_dict["vitals"]:
        if 40<=hr<=200:
            cleaned_vitals.append(hr)
    patient_dict["vitals"]=cleaned_vitals
    patient_dict["avg_hr"]=sum(patient_dict["vitals"])/len(patient_dict["vitals"])
    patient_dict["status"]=patient_status(patient_dict["avg_hr"])
    return patient_dict


# Dummy Data: A list of patient records with noisy data
ward_data = [
    {"id": "P001", "vitals": [70, 72, 350, 68]},  # 350 is noise
    {"id": "P002", "vitals": [55, 0, 58, 60]},    # 0 is noise
    {"id": "P003", "vitals": [110, 115, 108, 105]} # High but valid
]

# Boilerplate
ward_report = []

ward_report=[clean_dict(patient) for patient in ward_data]
print(ward_report)

