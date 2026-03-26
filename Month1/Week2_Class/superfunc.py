class Patient:
    def __init__(self, patient_id, vitals):
        print("Initializing Patient...")
        self.patient_id = patient_id
        self.vitals = vitals

class ICUPatient(Patient):
    def __init__(self, patient_id, vitals, icu_room_no):
        # 1. Use super() to call the Parent's __init__
        # This sets up patient_id and vitals automatically
        super().__init__(patient_id, vitals)
        
        # 2. Add the new attribute unique to ICUPatient
        print("Adding ICU specific data...")
        self.icu_room_no = icu_room_no

# Creating an ICU Patient
p1 = ICUPatient("ICU-99", [98, 72, 80], "Room 402")

print(f"ID: {p1.patient_id}, Room: {p1.icu_room_no}")