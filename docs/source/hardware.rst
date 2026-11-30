
Hardware Architecture
=====================

Microcontroller
---------------

The Raspberry Pi Pico W is the central
processing unit of the project.

GPS Module
----------

The NEO-6M GPS module communicates with
the microcontroller through UART0.

The module provides:

* Latitude
* Longitude
* Speed
* GPS fix status

IMU Sensor
----------

The MPU-6050 communicates through I2C0.

It provides:

* Three-axis acceleration
* Three-axis angular velocity

OLED Display
------------

The SSD1306 display communicates through I2C0.

It displays the collected GPS and IMU data.
