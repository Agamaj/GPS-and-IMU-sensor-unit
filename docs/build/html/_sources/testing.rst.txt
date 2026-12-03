Hardware Component Testing
==========================

MPU-6050 - Gyroscope and Accelerometer
--------------------------------------

The MPU-6050 was successfully tested using the Raspberry Pi Pico W and
MicroPython.

Acceleration and angular velocity data were successfully measured using I2C
communication.

**Test Status:** Successful

* `MPU-6050 Documentation <../../test%20codes/MPU6050.md>`_
* `MPU-6050 test code <../../test%20codes/MPU6050.py>`_

NEO-6M Module
-------------

The NEO-6M GPS module will be connected to the Raspberry Pi Pico W using the
UART0 interface.

The module will be used to receive GPS coordinates, speed, and satellite fix
status.

The test will verify UART communication, NMEA data reception, and GPS fix
validity.

**Test Status:** Successful

* `NEO-6M Documentation <../../test%20codes/NEO-6M.md>`_
* `NEO-6M test code <../../test%20codes/NEO-6M.py>`_

SSD1306 - OLED Display
----------------------

The SSD1306 OLED display will be connected to the Raspberry Pi Pico W using
the I2C0 interface.

The display will be used to show GPS coordinates, speed, Wi-Fi connection, GPS
fix status, and IMU measurements.

The test will verify I2C communication, text rendering, and display updates
using MicroPython.

**Test Status:** Successful

* `OLED Documentation <../../test%20codes/oled.md>`_
* `OLED test code <../../test%20codes/oled.py>`_

