import tkinter as tk
from tkinter import ttk # module


#data 
##ID>s1,s2..... / #TIME>2025-04-28 10:00 / TEMP>35.2 / STRESS>12.1 / DISP>.0002
sensor_data = [
    ("S1", "2025-04-28 10:00", 35.2, 12.1, 0.002),
    ("S2", "2025-04-28 10:00", 36.5, 14.0, 0.003),
    ("S1", "2025-04-28 11:00", 36.1, 12.5, 0.0021),
    ("S3", "2025-04-28 10:00", 34.0, 11.8, 0.0025),
    ("S2", "2025-04-28 11:00", 37.2, 14.3, 0.0031),
    ("S1", "2025-04-28 12:00", 37.0, 13.0, 0.0022),
]

# Organize readings per sensor (grouped in a dictionary: sensor_id as key, list of readings as value).
def organize_readings(sensor_data):
    sensor_dict = {}

    for record in sensor_data:
        sensor_id = record[0]
        timestamp = record[1]
        temperature = record[2]
        stress = record[3]
        displacement = record[4]

        if sensor_id in sensor_dict:
            sensor_dict[sensor_id].append((timestamp, temperature, stress, displacement))
        else:
            sensor_dict[sensor_id] = []
            sensor_dict[sensor_id].append((timestamp, temperature, stress, displacement))

    return sensor_dict

#How to DISPLAY new data and delete old data
def display_result(text):
    output.delete(1.0, tk.END)
    output.insert(tk.END, text)


def show_organized_data():
    sensor_dict = organize_readings(sensor_data)
    result = "Organized Data:\n"
    for sensor_id, readings in sensor_dict.items():
        result += f"{sensor_id}: {readings}\n"
    display_result(result)



#Identify unique sensors that recorded extreme values (e.g., temperature> 36.5 or stress > 13.5).
def Extreme_Sensors():
    stress_set = set()
    for record in sensor_data:
        sensor_id = record[0]
        temperature = record[2]
        stress = record[3]
        if stress > 13.0 or temperature > 36.5:
            stress_set.add(sensor_id)
    display_result(f"Sensors with stress > 13.0 or temperature > 36.5:\n{stress_set}")


#Compare readings from different time intervals (e.g., 10:00 vs 11:00).
def compare_intervals():
    result = ""
    for record in sensor_data:
        result += f"{record[0]} | {record[1]} | T: {record[2]} | S: {record[3]} | D: {record[4]}\n"
    display_result(result)


#Summarize data for each sensor by calculating: Max, Min, and Average temperature. & Max displacement.
def summarize_data():
    sensor_dict = organize_readings(sensor_data)
    result = ""
    for sensor_id, readings in sensor_dict.items():
        temps = [r[1] for r in readings]  # r = (timestamp, temp, stress, disp)
        stresses = [r[2] for r in readings]
        disps = [r[3] for r in readings]

        max_temp = max(temps)
        min_temp = min(temps)
        avg_temp = sum(temps) / len(temps)

        max_stress = max(stresses)
        min_stress = min(stresses)
        avg_stress = sum(stresses) / len(stresses)

        max_disp = max(disps)

        result += f"{sensor_id}:\n"
        result += f"  MaxT: {max_temp}, MinT: {min_temp}, AvgT: {avg_temp:.2f}\n"
        result += f"  MaxS: {max_stress}, MinS: {min_stress}, AvgS: {avg_stress:.2f}\n"
        result += f"  MaxD: {max_disp}\n"

    display_result(result)

#Use a set to extract unique sensor IDs where stress > 13.0. 
def stress_sensors():
    stress_set = {i[0] for i in sensor_data if i[3] > 13.0}
    display_result(f"Sensors with stress > 13.0:\n{stress_set}")


#Extract all timestamps into a list, sort them, and display the sorted list.
def sorted_timestamps():
    timestamps = []
    for record in sensor_data:
        timestamps.append(record[1])
    timestamps.sort()
    result = "Sorted timestamps:\n"
    for t in timestamps:
        result += f"{t}\n"
    display_result(result)

# Create a tuple containing the most recent reading for each sensor and display it.
def latest_readings():
    latest_dict = {}

    for record in sensor_data:
        sensor_id = record[0]
        timestamp = record[1]

        if sensor_id not in latest_dict:
            latest_dict[sensor_id] = record
        else:
            if timestamp > latest_dict[sensor_id][1]:
                latest_dict[sensor_id] = record

    most_recent_readings = tuple(latest_dict.values())

    display_result(f"Latest reading for each sensor:\n{most_recent_readings}")


root = tk.Tk()
root.title("Sensor Data Analyzer")
style = ttk.Style()
style.configure("TButton",
                foreground="#800080",
                background="#0F1F2A",
                padding=12,
                font=("Arial", 16, "bold"))
style.map("TButton",background=[("active", "#1A1017")])
frame = ttk.Frame(root, padding=14)
frame.grid()

ttk.Label(frame, text="Sensor Data Analysis", font=("Arial", 20, "bold")).grid(column=0, row=0, columnspan=5, pady=5)
ttk.Button(frame, text="Organize Data", command=show_organized_data).grid(column=0, row=1, sticky="we", padx=5, pady=5)
ttk.Button(frame, text="Extreme Sensors", command=Extreme_Sensors).grid(column=1, row=1, sticky="we", padx=5, pady=5)
ttk.Button(frame, text="Compare", command=compare_intervals).grid(column=0, row=2, sticky="we", padx=5, pady=5)
ttk.Button(frame, text="Summarize Data", command=summarize_data).grid(column=1, row=2, sticky="we", padx=5, pady=5)
ttk.Button(frame, text="Stress > 13 Sensors", command=stress_sensors).grid(column=0, row=3, sticky="we", padx=5, pady=5)
ttk.Button(frame, text="Sorted Timestamps", command=sorted_timestamps).grid(column=1, row=3, sticky="we", padx=5, pady=5)
ttk.Button(frame, text="Latest Readings", command=latest_readings).grid(column=0, row=4, columnspan=2, sticky="we", padx=5, pady=5)


output = tk.Text(frame, height=20, width=170, font=("Courier", 10))
output.grid(column=0, row=5, columnspan=2, pady=10)
root.mainloop()
