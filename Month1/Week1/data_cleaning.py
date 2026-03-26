# Problem: Iterate through raw_sensor_data. 
# Attempt to convert each value to a float and add it to a 'clean_data' list.
# Handle the ValueError that occurs when the "ERROR" string is encountered.

raw_sensor_data = [72, 75, "ERROR", 80, 78]
clean_data = []

# Write your try/except loop here:
for value in raw_sensor_data:
    try:
        clean_data.append(float(value))
    except ValueError:
        pass
    
for value in clean_data:
    print(value)
