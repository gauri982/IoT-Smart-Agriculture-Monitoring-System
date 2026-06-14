import random
import time
import csv
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

CSV_FILE="data/sensor_logs.csv"

with open(CSV_FILE,"w",newline="") as f:
    writer=csv.writer(f)
    writer.writerow([
        "Time",
        "Moisture",
        "Temp",
        "Humidity",
        "Light",
        "Water",
        "Pump"
    ])

print("\nSMART AGRICULTURE STARTED\n")

for i in range(20):

    moisture=random.randint(20,90)
    temp=random.randint(20,45)
    humidity=random.randint(40,90)
    light=random.randint(100,900)
    water=random.randint(10,100)

    pump="OFF"

    if moisture<40:
        pump="ON"

    if temp>38:
        print("ALERT → HIGH TEMP")

    if water<25:
        print("ALERT → LOW WATER")

    print(
        moisture,
        temp,
        humidity,
        light,
        water,
        pump
    )

    with open(CSV_FILE,"a",newline="") as f:

        writer=csv.writer(f)

        writer.writerow([
            datetime.now(),
            moisture,
            temp,
            humidity,
            light,
            water,
            pump
        ])

    time.sleep(1)

df=pd.read_csv(CSV_FILE)

plt.figure(figsize=(8,5))

plt.plot(df["Moisture"])

plt.title(
"Smart Agriculture Moisture Monitoring"
)

plt.xlabel("Reading")

plt.ylabel("Moisture")

plt.savefig(
"outputs/dashboard.png"
)

plt.show()

print("\nDONE")