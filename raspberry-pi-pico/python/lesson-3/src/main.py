from machine import Pin, I2C
from drivers import bmp180
import time

if __name__ == "__main__" :
    # Main entrypoint. Primary code functions start here.
    
    # Initialize I2C bus 1. On the Pico, GP18 (SDA, physical pin 24) and
    # GP19 (SCL, physical pin 25) belong to I2C1, so the bus id must be 1.
    bus =  I2C(1,
               scl=Pin(19),
               sda=Pin(18),
               freq=100000)
    
    # Initialize BMP180 with previously defined I2C config
    bmp180 = bmp180.BMP180(bus)
    
    bmp180.oversample_sett = 2 # Accuracy, as defined in driver docs: https://github.com/micropython-IMU/micropython-bmp180
    bmp180.baseline = 101325   # Baseline pressure, as defined in driver docs: https://github.com/micropython-IMU/micropython-bmp180

    while True:
        temp = bmp180.temperature  # Capture temperature, assign to `temp` variable
        p = bmp180.pressure        # Capture pressure, assign to `p` variable
        altitude = bmp180.altitude # Capture altitude, assign to `altitude` variable
        
        # Print results to console
        print("Temperature (C):\t %d" % temp)
        print("Pressure (Pa):  \t %d" % p)
        print("Altitude (m):   \t %d" % altitude)
        print("")
        time.sleep(1)