# ds18b20_HA
DS18B20 Temperature sensor with Home Assistant Integration </br>

This python script reads a temperature from a DS18B20 sensor connected to a GPIO pin on a raspberry Pi via the one-wire protocol </br>

We use the GPIO4, because it´s the standard one but you may want to </br> add more sensors to the bus and use other GPIO pins. </br>
Before you connect the DS18B20 sensor, make sure you place a 4,7k Resistor between +3,3V and GPIO4. </br>
After the connection you check via raspi-config that the w1 protocol is active (interface options, I7) </br> (you got to have admin rights for this) 
Now go to the /sys/bus/w1/devices directory, you should see a directory starting with "28", this is the hexadecimal address of the sd18b20 sensor </br>
Go into this directory and check with the command "cat w1_slave" if the sensor is active and creating values </br>
-> CRC=cf, YES plus a "t" value in the second line makes us happy </br>
</br>
Now the script should give you a temperature every second and sends it also as variable "heim_system_sen1" to your home assistant json API (port 8123) </br>
Don´t forget to update in the script: </br>
1) your HA_URL </br>
2) your HA_TOKEN </br>
