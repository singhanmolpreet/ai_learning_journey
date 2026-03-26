# Problem Statement: 
# Implement a __str__ method to provide a clinical summary.
# 1. The output should be: "Patient [ID] - Avg HR: [AVG]"

class Patient:
    def __init__(self, patient_id, vitals):
        self.patient_id = patient_id
        self.vitals = vitals

    def get_average(self):
        return sum(self.vitals) / len(self.vitals)

    # TODO: Define the __str__ method
    def __str__(self):
        avg_hr=sum(self.vitals)/len(self.vitals)
        return f"Patient {self.patient_id} - Avg HR: {avg_hr}"

# Dummy Data
p1 = Patient("P-101", [70, 80, 90])
print(p1)