gyros_lib.py
============
Gyroscope and accelerometer library for interacting with the MPU6050 6-axis sensor via I2C
Provides sensor calibration to measure resting gyroscope offsets and initial gravity vectors
Processes motion data using a complementary filter to yield linear acceleration, velocity, and angular velocity via the read() method
Includes an init_mpu6050() helper function to easily scan and initialize the sensor on the I2C bus.

.. automodule:: gyros_lib
	:members:
	:show-inheritance: