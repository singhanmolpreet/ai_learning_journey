def check_patient_status(vitals):
    # 1. Using any() - The "Tripwire"
    # Returns True if even one value is outside the safe range (40-180)
    has_emergency = any(v < 40 or v > 180 for v in vitals)    #Returns False if any value v<40 or v>180
    
    # 2. Using all() - The "Integrity Check"
    # Returns True only if every reading is above 0 (valid data)
    sensors_active = all(v > 0 for v in vitals)   #Returns True if all values are v>0

    print(f"Vitals Data: {vitals}")
    
    if has_emergency:
        print("Status: 🚨 EMERGENCY - Out of range value detected!")
    
    if not sensors_active:
        print("Status: ⚠️ WARNING - One or more sensors are offline (reading 0).")
    
    if sensors_active and not has_emergency:
        print("Status: ✅ Patient Stable.")

# --- Test Cases ---

# Case A: Everything is fine
check_patient_status([72, 120, 80])

# Case B: One value is dangerously high (any() triggers)
check_patient_status([72, 195, 80])

# Case C: A sensor is reporting 0 (all() fails)
check_patient_status([72, 0, 80])