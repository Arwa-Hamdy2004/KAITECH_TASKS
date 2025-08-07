##ID>s1,s2..... / #TIME>2025-04-28 10:00 / TEMP>35.2 / STRESS>12.1 / DISP>.0002
sensor_data = [
    ("S1", "2025-04-28 10:00", 35.2, 12.1, 0.002),
    ("S2", "2025-04-28 10:00", 36.5, 14.0, 0.003),
    ("S1", "2025-04-28 11:00", 36.1, 12.5, 0.0021),
    ("S3", "2025-04-28 10:00", 34.0, 11.8, 0.0025),
    ("S2", "2025-04-28 11:00", 37.2, 14.3, 0.0031),
    ("S1", "2025-04-28 12:00", 37.0, 13.0, 0.0022),
]

# 1.  Organize readings per sensor.

sensor_dict = {}

for record in sensor_data:
    sensor_id = record[0]
    timestamp = record[1]
    temperature = record[2]
    stress = record[3]
    displacement = record[4]

    # if sensor exists > add value
    if sensor_id in sensor_dict:
        sensor_dict[sensor_id].append((timestamp, temperature, stress, displacement))
    #sensor is new > make his own    
    else:
        sensor_dict[sensor_id] = []
        sensor_dict[sensor_id].append((timestamp, temperature, stress, displacement))

print("Readings:")
for sensor_id in sensor_dict:
    print(sensor_id, ":", sensor_dict[sensor_id])



# 2. Identify unique sensors with extreme values.

#set for unique
high_stress_sensors = set()

for record in sensor_data:
    sensor_id = record[0]
    stress = record[3]
    if stress > 13.0:
        high_stress_sensors.add(sensor_id)

print("\nHigh stress sensors (>13):")
print(high_stress_sensors)

# # 3. Compare readings from different time intervals.

print("\nComparisons:")
for record in sensor_data:
    print(record[0], "|", record[1], "| T:", record[2], "| S:", record[3], "| D:", record[4])



# 4. Summarize the data by calculating max, min, and average readings per sensor.
print("\nStats:")

for sensor_id in sensor_dict:
    readings = sensor_dict[sensor_id]
    temps = []
    stresses = []
    disps = []

    for reading in readings:
        temps.append(reading[1])
        stresses.append(reading[2])
        disps.append(reading[3])

    max_temp = max(temps)
    min_temp = min(temps)
    
    sum_temp = 0
    for t in temps:
        sum_temp += t
    avg_temp = sum_temp / len(temps)

    max_stress = max(stresses)
    min_stress = min(stresses)
    sum_stress = 0
    for s in stresses:
        sum_stress += s
    avg_stress = sum_stress / len(stresses)

    max_disp = max(disps)

    print(sensor_id)
    print("  MaxT:", max_temp, "MinT:", min_temp, "AvgT:", avg_temp)
    print("  MaxS:", max_stress, "MinS:", min_stress, "AvgS:", avg_stress)
    print("  MaxD:", max_disp)

# 5. Extract all timestamps into a list and sort them.

timestamps = []

for record in sensor_data:
    timestamps.append(record[1])

timestamps.sort()

print("\nTimestamps sorted:")
for t in timestamps:
    print(t)

# 6. Create a tuple of the most recent reading for each sensor.

latest_readings = {}

for record in sensor_data:
    sensor_id = record[0]
    timestamp = record[1]

    if sensor_id not in latest_readings:
        latest_readings[sensor_id] = record
    else:
        if timestamp > latest_readings[sensor_id][1]:
            latest_readings[sensor_id] = record

most_recent_readings = tuple(latest_readings.values())

print("\nLatest readings:")
print(most_recent_readings)
