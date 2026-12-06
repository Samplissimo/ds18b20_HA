import os
import time
import glob
import json
import requests

os.system('modprobe w1-gpio')
os.system('modprobe w1-therm')

HA_URL = "http://HA_HOST_IP:8123/api/states/sensor.heiz_system_sen1"
HA_TOKEN = "your longlife token here"  # Replace with your actual Home Assistant token

base_dir = '/sys/bus/w1/devices/'
device_folder = glob.glob(base_dir + '28*')[0]
temp_sensor = device_folder + '/w1_slave'

def temp_raw():
    f = open(temp_sensor, 'r')
    lines = f.readlines()
    f.close()
    return lines

def send_to_ha(temperature, sensor_name):
    headers = {
        "Authorization": f"Bearer {HA_TOKEN}",
        "Content-Type": "application/json"
    }
    data = {
        "state": temperature,
        "attributes":  {
            "unit_of_measurement": "°C",
            "friendly_name": sensor_name,
            "icon": "mdi:thermometer"
        }
    }
    response = requests.post(f"{HA_URL}", headers=headers, data=json.dumps(data))

    if response.status_code == 200:
        print("Temperature sent successfully")
    else:
        print("Failed to send temperature")

def read_temp():
    lines = temp_raw()
    while 'YES' not in lines[0]:
        time.sleep(0.2)
        lines = temp_raw()
    equals_pos = lines[1].find('t=')
    if equals_pos != -1:
        temp_string = lines[1][equals_pos+2:]
        temp_c = round(float(temp_string) / 1000, 1)
        return temp_c

while True:
    temp = read_temp()
    send_to_ha(temp, "heiz_system_sen1")
    print(temp)
    time.sleep(1)