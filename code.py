import csv
import random
import time
from datetime import datetime
import matplotlib.pyplot as plt

FILE_NAME = "sensor_data.csv"

# Create CSV file with headers
def create_file():
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Time", "Temperature (°C)", "Humidity (%)"])

# Simulate sensor data
def generate_sensor_data():
    temperature = round(random.uniform(20, 40), 2)
    humidity = round(random.uniform(30, 80), 2)
    return temperature, humidity

# Store data
def store_data(temp, hum):
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now(), temp, hum])

# Alert system
def check_alerts(temp, hum):
    if temp > 35:
        print("⚠ ALERT: High Temperature!")
    if hum > 70:
        print("⚠ ALERT: High Humidity!")

# Plot data
def plot_data():
    times = []
    temps = []
    hums = []

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            times.append(row[0])
            temps.append(float(row[1]))
            hums.append(float(row[2]))

    plt.figure()
    plt.plot(temps, label="Temperature")
    plt.plot(hums, label="Humidity")
    plt.xlabel("Readings")
    plt.ylabel("Values")
    plt.title("IoT Sensor Data Monitoring")
    plt.legend()
    plt.show()

# Main program
def main():
    create_file()
    print("📡 IoT Sensor Data Monitoring Started...\n")

    for _ in range(10):  # simulate 10 readings
        temp, hum = generate_sensor_data()
        store_data(temp, hum)
        print(f"Temp: {temp}°C | Humidity: {hum}%")
        check_alerts(temp, hum)
        time.sleep(1)

    plot_data()

main()
