Hardware
========

This project uses a Raspberry Pi Pico W microcontroller to collect GPS
position data and measurements from an IMU sensor. The measured values are
displayed on an OLED screen.

Bill of Materials (BOM)
-----------------------

.. list-table:: Hardware components
   :header-rows: 1
   :widths: 6 24 24 12 34

   * - No.
     - Component
     - Model
     - Quantity
     - Purpose
   * - 1
     - Microcontroller
     - Raspberry Pi Pico W
     - 1
     - Main control unit
   * - 2
     - GPS Module
     - u-blox NEO-6M
     - 1
     - GPS position and speed
   * - 3
     - Gyroscope & Accelerometer
     - MPU-6050 (GY-521)
     - 1
     - Angular velocity and acceleration
   * - 4
     - OLED Display
     - SSD1306 (I2C, 128x64)
     - 1
     - Displaying measured data
   * - 5
     - Pressure Sensor (Optional)
     - BMP280 / BME280
     - 1
     - Atmospheric pressure measurement
   * - 6
     - Breadboard
     - 400/830 tie-points
     - 1
     - Prototype assembly
   * - 7
     - Jumper Wires
     - Dupont
     - 1 set
     - Electrical connections
   * - 8
     - USB Cable
     - Micro-USB
     - 1
     - Power supply and programming
   * - 9
     - Button
     - Unknown
     - 1
     - Switching between screen modes

Communication Interfaces
------------------------

.. list-table:: Communication interfaces
   :header-rows: 1
   :widths: 30 25 45

   * - Component
     - Interface
     - Pico W Pins
   * - GPS NEO-6M
     - UART0
     - GP0 (TX), GP1 (RX)
   * - IMU MPU-6050
     - I2C0
     - GP4 (SDA), GP5 (SCL)
   * - OLED SSD1306
     - I2C0
     - GP4 (SDA), GP5 (SCL)

The IMU sensor and OLED display share the same I2C bus.

Pin Connections
---------------

GPS NEO-6M
~~~~~~~~~~

* GPS TX -> Pico GP1 (UART0 RX)
* GPS RX -> Pico GP0 (UART0 TX)
* GPS VCC -> Compatible power supply
* GPS GND -> Pico GND

IMU MPU-6050
~~~~~~~~~~~~

* VCC -> Pico 3V3
* GND -> Pico GND
* SDA -> Pico GP4
* SCL -> Pico GP5

OLED SSD1306
~~~~~~~~~~~~

* VCC -> Pico 3V3
* GND -> Pico GND
* SDA -> Pico GP4
* SCL -> Pico GP5

Power Supply
------------

* Raspberry Pi Pico W: 5 V via USB
* IMU MPU-6050: 3.3 V
* OLED SSD1306: 3.3 V
* GPS NEO-6M: According to module specifications
* Common GND for all components

Schematic
---------

.. image:: ../../Schema/Schema10.png
   :alt: GPS and IMU Sensor Unit schematic
   :align: center