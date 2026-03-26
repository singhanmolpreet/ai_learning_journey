# Problem Statement: 
# Update the 'patient_record' dictionary with the cleaned data.
# 1. Replace the old 'vitals' list with 'cleaned_vitals'.
# 2. Update 'avg_hr' with the new 'avg_vitals' value.

# Existing record (from our previous steps)
patient_record = {
    "id": "PID-9928",
    "vitals": [72, -5, 80, 300, 68, 0, 74], 
    "avg_hr": 84.14 # The old average including errors
}

# The clean data you just generated
cleaned_vitals = [72, 80, 68, 74]
avg_vitals = 73.5

# TODO: WRITE YOUR LOGIC HERE
patient_record['vitals']=cleaned_vitals
patient_record['avg_hr']=avg_vitals
print(patient_record)
# HALT: Print the final patient_record to confirm the update.