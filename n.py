Tejeropatients = { "Ana": [80, 50, 150, 90, 140, 35, 78],
                   "Ben": [130, 140, 135, 90, 140, 160, 87],
                   "Carlo": [90, 100, 95, 90, 140, 60, 123] }

print()
for people, numero in Tejeropatients.items():

    for patient_name, readings in Tejeropatients.items():
        print(f"Patient: {patient_name}")
        high_readings_count = 0
        for value in readings:
            if value > 120:
                print(value,"high")
            else:
                print(value, "normal")
                highest = max(numero)
                lowest = min(numero)

                print("highest of:", highest)
                print("lowest of:", lowest)
                print()