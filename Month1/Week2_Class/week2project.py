# Problem Statement: Build the Ward Management System.

class Patient:
    def __init__(self, patient_id, vitals):
        self.patient_id = patient_id
        self.vitals = vitals

    def get_average(self):
        return sum(self.vitals) / len(self.vitals)

    def get_status(self):
        avg = self.get_average()
        return "Stable" if 60 <= avg <= 100 else "Warning"

    def __str__(self):
        return f"{self.patient_id} | Avg: {self.get_average():.1f} | Status: {self.get_status()}"

class ICUPatient(Patient):
    def is_critical(self):
        return any(v < 40 or v > 180 for v in self.vitals)

    # TODO: Override get_status() for ICUPatient. 
    # If is_critical() is True, return "CRITICAL ALERT". 
    # Otherwise, use the logic from the parent class (Patient).
    def get_status(self):
        if self.is_critical():
            return "CRITICAL ALERT"
        return super().get_status()             #super() checks the parent class

# Dummy Data: A mix of general and ICU patients
ward = [
    Patient("P-001", [70, 75, 80]),
    ICUPatient("ICU-99", [110, 195, 105]), # High HR trigger
    Patient("P-002", [50, 55, 50]),        # Low avg trigger
    ICUPatient("ICU-101", [70, 72, 75])    # Stable ICU
]

# TODO: WRITE YOUR LOGIC HERE
# Loop through the 'ward' list and print each patient object.
# Because of our __str__ and inheritance, this should produce a clean report.
for patient in ward:
    print(patient)