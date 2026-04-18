# Problem Statement: 
# Organize raw clinical data into a structured patient record.
# 1. Create a dictionary named 'patient_record'.
# 2. Assign the 'patient_id' and 'vitals_list' to the dictionary.
# 3. Calculate the 'average_heart_rate' from the list and add it to the dictionary.

# Dummy Data
patient_id = "PID-9928"
vitals_list = [72, 75, 80, 68, 74]  # Heart rate readings (BPM)

# Boilerplate
patient_record = {}

patient_record["id"]=patient_id
patient_record["vitals"]=vitals_list
patient_record["avg_hr"]=sum(vitals_list)/len(vitals_list)
print(patient_record)