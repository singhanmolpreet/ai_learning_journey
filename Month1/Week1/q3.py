# Problem Statement: 
# Based on the 'avg_hr' in the patient_record, determine the clinical status.
# 1. If avg_hr > 100, print "Status: Tachycardia Alert"
# 2. If avg_hr < 60, print "Status: Bradycardia Alert"
# 3. Otherwise, print "Status: Normal"
patient_id = "PID-9928"
vitals_list = [72, 75, 80, 68, 74]  # Heart rate readings (BPM)

# Boilerplate
patient_record = {}

patient_record["id"]=patient_id
patient_record["vitals"]=vitals_list
patient_record["avg_hr"]=sum(vitals_list)/len(vitals_list)

avg_hr = patient_record["avg_hr"]

# TODO: WRITE YOUR LOGIC HERE
# Use if/elif/else to evaluate avg_hr
if avg_hr>100:
    print("Status: Tachycardia Alert")
elif avg_hr<60:
    print("Status: Bradycardia Alert")
else:
    print("Status: Normal")