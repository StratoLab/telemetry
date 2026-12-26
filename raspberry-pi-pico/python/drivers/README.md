# Drivers

Drivers are code modules that let MicroPython talk to the modules attached to the Raspberry Pi Pico, without writing the low-level code yourself.

Where possible, StratoLab uses maintained libraries from [micropython-lib](https://github.com/micropython/micropython-lib), MicroPython's official package index. Students install these in Thonny with _Tools > Manage Packages_; Thonny saves them to the `/lib` folder on the Pico. Only drivers with no maintained package live in this folder, and StratoLab maintains them.

| Module | Driver | Source | Install | Import |
| ------ | ------ | ------ | ------- | ------ |
| BMP-180 (temperature, pressure) | `bmp180.py` | This folder (StratoLab maintained) | Copy to `/drivers` on the Pico | `from drivers import bmp180` |
| GT-U7 (GPS) | `gtu7.py` | This folder (written for StratoLab) | Copy to `/drivers` on the Pico | `from drivers import gtu7` |
| HW-125 (SD card) | `sdcard` | [micropython-lib](https://github.com/micropython/micropython-lib/tree/master/micropython/drivers/storage/sdcard) | Thonny: Manage Packages > `sdcard` | `import sdcard` |
| SSD1306 (OLED) | `ssd1306` | [micropython-lib](https://github.com/micropython/micropython-lib/tree/master/micropython/drivers/display/ssd1306) | Thonny: Manage Packages > `ssd1306` | `from ssd1306 import SSD1306_I2C` |

## BMP-180 Driver

Originally from the [micropython-bmp180](https://github.com/micropython-IMU/micropython-bmp180) project (commit `775d529`, 2018). That project is no longer maintained and no maintained MicroPython package exists for the BMP-180, so StratoLab keeps and maintains this copy. One change from upstream: `self._bmp_i2c.start()` is commented out, because the Pico's hardware `machine.I2C` has no `start()` method.

## GT-U7 Driver

This driver is perhaps less a driver and more a simplification of handling the streaming inputs from the GPS module itself. It was written specifically for this project.

### GPS data returned from GT-U7 module

All GPS sentence data can be found at the [NMEA sentence information](http://aprs.gids.nl/nmea/) website.

|$GPXXX  | Description |
| ------ | ----------- |
| $GPGGA | Global Positioning System Fix Data. 3D location and accuracy data. |
| $GPGSA | GPS DOP and active satellites |
| $GPGSV | Detailed information of the GPS satellite |
| $GPGLL | Geographic Latitude and Longitude |
| $GPRMC | Position, velocity and time |
| $GPVTG | Dual ground/water speed |

## SD Card and SSD1306 Libraries

Both come from micropython-lib and are updated there. In Thonny, open _Tools > Manage Packages_, search for `sdcard` or `ssd1306`, and choose the result from micropython-lib. To update a library later, reinstall it from the same screen.
