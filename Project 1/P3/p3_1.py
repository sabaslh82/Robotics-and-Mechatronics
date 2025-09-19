import serial
import time

port = 'COM6'
baud_rate = 9600

# Open serial port
arduino = serial.Serial(port, baud_rate)

try:
    while True:
        # Read data from Arduino
        data = arduino.readline().decode().strip()
        if data:
            values = [float(val.split(':')[1].strip()) for val in data.split('|')]
            roll, pitch, yaw = values
            print("Roll: {}, Pitch: {}, Yaw: {}".format(roll, pitch, yaw))
        time.sleep(0.001)

except KeyboardInterrupt:
    # Close serial port on Ctrl+C
    arduino.close()
