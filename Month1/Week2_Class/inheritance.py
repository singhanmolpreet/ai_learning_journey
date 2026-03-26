# Problem Statement: 
# 1. Create a class 'ICUPatient' that inherits from 'Patient'.
# 2. Add a method 'is_critical()' that returns True if any single 
#    vital reading is > 180 or < 40.

class Patient:
    def __init__(self, patient_id, vitals):
        self.patient_id = patient_id
        self.vitals = vitals

    def get_average(self):
        return sum(self.vitals) / len(self.vitals)

# TODO: Define ICUPatient inheriting from Patient
class ICUPatient(Patient):
    def is_critical(self):
        return any(vital<40 or vital>180 for vital in self.vitals)

# Dummy Data
icu_p1 = ICUPatient("ICU-001", [75, 190, 80]) # Should be critical

# HALT: I'll wait for the ICUPatient definition and the result of is_critical().