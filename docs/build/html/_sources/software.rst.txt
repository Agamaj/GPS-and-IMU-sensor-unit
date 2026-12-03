Software
========

Software Environment
--------------------

* **Programming Language:** MicroPython
* **Development Environment:** Thonny / Visual Studio Code
* **Version Control:** Git / GitHub

Project Functionality
---------------------

The project performs the following operations:

#. Receive GPS data via UART.
#. Check GPS fix status.
#. Read acceleration and angular velocity from the IMU.
#. Process sensor data using the Raspberry Pi Pico W.
#. Display GPS and IMU measurements on the OLED.
#. Indicate unavailable or invalid GPS data.

Software Architecture
---------------------

The application uses a modular software architecture:

.. list-table:: Software modules
   :header-rows: 1
   :widths: 25 75

   * - Module
     - Function
   * - ``main.py``
     - System initialization, task scheduling, and integration.
   * - ``gyros_lib.py``
     - MPU-6050 initialization, calibration, and measurements.
   * - ``gps_lib.py``
     - GPS communication and data processing.
   * - ``oled_lib.py``
     - OLED visualization and navigation interface.
   * - ``wifi_utils.py``
     - Wi-Fi connection and disconnection management.
   * - ``config.py``
     - Wi-Fi configuration parameters.

Main Application
----------------

The main program combines the individual modules into one application.
