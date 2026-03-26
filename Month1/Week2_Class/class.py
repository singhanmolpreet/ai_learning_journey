# Problem Statement: 
# Create a Patient class to encapsulate clinical data and logic.
# 1. Define an __init__ method that takes 'patient_id' and 'vitals'.
# 2. Define a method 'get_average()' that returns the mean of the vitals.

# Boilerplate
class Patient:
    def __init__(self, patient_id, vitals):
        self.patient_id=patient_id
        self.vitals=vitals
        

    def get_average(self):
        avg=sum(self.vitals)/len(self.vitals)
        return avg

# Dummy Data
p1 = Patient("P-101", [72, 75, 80])

print(p1.get_average()) 