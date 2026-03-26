# Problem Statement: 
# 1. Iterate through 'raw_vitals'.
# 2. Only add values to 'cleaned_vitals' if they are between 30 and 250.
# 3. Update the patient_record with the new average of the CLEANED data.

# Dummy Data
raw_vitals = [72, -5, 80, 300, 68, 0, 74] 

# Boilerplate
cleaned_vitals = []

for bpm in raw_vitals:
    if 30<=bpm<=250:
        cleaned_vitals.append(bpm)

avg_vitals=sum(cleaned_vitals)/len(cleaned_vitals)

# HALT: Calculate the new average and print cleaned_vitals.
print(cleaned_vitals)
print(avg_vitals)