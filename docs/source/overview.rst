System Overview
===============

Device Functionality
--------------------

Every second, the microcontroller (MCU) reads raw sensor data and computes
location, acceleration/speed, and the direction of movement. Results are
shown on the OLED display. A small direction arrow or GPS and Wi-Fi indicators
for network stability may also be added. These visual indicators are optional
and do not need to be included in the code.

Program Functionality and Timing
--------------------------------

The main application integrates the GPS NEO-6M, MPU-6050, and SSD1306 OLED
display using MicroPython on the Raspberry Pi Pico W.

The program uses a non-blocking main loop with periodically scheduled
operations based on ``time.ticks_ms()``.

Task Scheduling
---------------

The application schedules the following tasks:

.. list-table:: Task schedule
   :header-rows: 1
   :widths: 25 25 50

   * - Task
     - Interval
     - Description
   * - GPS data processing
     - Every main loop iteration
     - Processes incoming NMEA data.
   * - IMU measurement
     - 20 ms (50 Hz)
     - Reads acceleration and angular velocity from the MPU-6050.
   * - OLED update
     - 150 ms (~6.67 Hz)
     - Updates sensor data, navigation, and status icons.
   * - Wi-Fi connection check
     - 5000 ms (5 s)
     - Checks connection status and attempts reconnection if necessary.
   * - Wi-Fi icon blinking
     - 750 ms
     - Indicates disconnected Wi-Fi using a periodic timer.
   * - GPS data timeout
     - 3000 ms (3 s)
     - Determines whether received GPS data is recent.
   * - Button debounce
     - 250 ms
     - Prevents unintended multiple screen switches.
   * - IMU reconnection attempt
     - 2000 ms (2 s)
     - Attempts to restore communication with the MPU-6050.
   * - Initial IMU calibration
     - Once at startup (~600 ms)
     - Calculates offsets using 60 samples with a 10 ms delay.
   * - IMU recalibration
     - After reconnection (~200 ms)
     - Uses 40 samples with a 5 ms delay.
   * - Main loop delay
     - 5 ms
     - Reduces unnecessary CPU usage.

Timing and Concurrency
----------------------

The application uses cooperative task scheduling based on
``time.ticks_ms()`` and ``time.ticks_diff()``.

Individual operations are executed at predefined intervals within the main
loop. A separate periodic hardware timer controls the blinking Wi-Fi status
icon.

The display mode is controlled manually using a push button connected to
GPIO17.

The specified intervals represent nominal software timing. Actual execution
times may vary depending on communication, sensor calibration, and Wi-Fi
reconnection.

Error Handling
--------------

The program includes basic error handling:

* Invalid GPS fixes are clearly indicated.
* Outdated GPS coordinates are rejected.
* I2C devices are checked during initialization.
* Sensor communication errors are reported.
* Unavailable IMU data is not displayed as a valid measurement.

.. note::

   The listed intervals are software scheduling targets. Actual timing may
   vary depending on UART data processing, I2C communication, and display
   updates.

