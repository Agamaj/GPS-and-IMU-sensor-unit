from machine import I2C
import math
import struct
import time


class MPU6050:
    """Class for interacting with the MPU6050 6-axis accelerometer and gyroscope via I2C."""

    def __init__(self, i2c, address=0x68):
        """Initialize the MPU6050 sensor.

        :param i2c: Initialized I2C bus object.
        :type i2c: machine.I2C
        :param address: I2C address of the sensor (default: 0x68).
        :type address: int
        """
        self.i2c = i2c
        self.address = address
        self.gyro_offset = [0.0, 0.0, 0.0]
        self.gravity = [0.0, 0.0, 9.80665]
        self.linear_accel = [0.0, 0.0, 0.0]
        self.velocity = [0.0, 0.0]
        self.last_update_ms = time.ticks_ms()

        # Wake up sensor
        self.i2c.writeto_mem(self.address, 0x6B, b'\x00')
        time.sleep_ms(50)
        # Accelerometer range: +/- 2g
        self.i2c.writeto_mem(self.address, 0x1C, b'\x00')
        # Gyroscope range: +/- 250 deg/s
        self.i2c.writeto_mem(self.address, 0x1B, b'\x00')
        time.sleep_ms(50)

    def read_raw(self):
        """Read raw accelerometer and gyroscope data from the sensor.

        :return: Tuple of raw integer values (ax, ay, az, temp, gx, gy, gz).
        :rtype: tuple
        """
        data = self.i2c.readfrom_mem(self.address, 0x3B, 14)
        return struct.unpack(">hhhhhhh", data)

    def calibrate(self, samples=60, delay_ms=10):
        """Measure the resting gyroscope offset and initial gravity vector on a flat surface.

        :param samples: Number of samples to average (default: 60).
        :type samples: int
        :param delay_ms: Delay between samples in milliseconds (default: 10).
        :type delay_ms: int
        :return: Calculated gyroscope offsets [x, y, z].
        :rtype: list
        """
        g_offsets = [0.0, 0.0, 0.0]
        grav_acc = [0.0, 0.0, 0.0]

        for _ in range(samples):
            ax, ay, az, _, gx, gy, gz = self.read_raw()
            grav_acc[0] += (ax / 16384.0) * 9.80665
            grav_acc[1] += (ay / 16384.0) * 9.80665
            grav_acc[2] += (az / 16384.0) * 9.80665

            g_offsets[0] += gx / 131.0
            g_offsets[1] += gy / 131.0
            g_offsets[2] += gz / 131.0
            time.sleep_ms(delay_ms)

        self.gravity = [val / samples for val in grav_acc]
        self.gyro_offset = [val / samples for val in g_offsets]
        self.linear_accel = [0.0, 0.0, 0.0]
        self.velocity = [0.0, 0.0]
        self.last_update_ms = time.ticks_ms()
        return self.gyro_offset

    def read(self):
        """Read processed sensor data including acceleration, linear acceleration, velocity, and angular velocity.

        :return: Dictionary containing parsed sensor values.
        :rtype: dict
        """
        now = time.ticks_ms()
        dt = time.ticks_diff(now, self.last_update_ms) / 1000.0
        self.last_update_ms = now
        if dt <= 0.0 or dt > 0.25:
            dt = 0.02

        ax, ay, az, _, gx, gy, gz = self.read_raw()

        # Raw acceleration [m/s^2]
        raw_ax = (ax / 16384.0) * 9.80665
        raw_ay = (ay / 16384.0) * 9.80665
        raw_az = (az / 16384.0) * 9.80665

        # Angular velocity [deg/s]
        gyro_x = (gx / 131.0) - self.gyro_offset[0]
        gyro_y = (gy / 131.0) - self.gyro_offset[1]
        gyro_z = (gz / 131.0) - self.gyro_offset[2]

        # Stationary state detection
        gyro_mag = math.sqrt(gyro_x * gyro_x + gyro_y * gyro_y + gyro_z * gyro_z)
        acc_mag = math.sqrt(raw_ax * raw_ax + raw_ay * raw_ay + raw_az * raw_az)
        is_stationary = (gyro_mag < 4.0) and (abs(acc_mag - 9.80665) < 0.35)

        # Rotate gravity vector based on gyroscope data
        wx = math.radians(gyro_x)
        wy = math.radians(gyro_y)
        wz = math.radians(gyro_z)

        gx_est, gy_est, gz_est = self.gravity
        g_gyro_x = gx_est - (wy * gz_est - wz * gy_est) * dt
        g_gyro_y = gy_est - (wz * gx_est - wx * gz_est) * dt
        g_gyro_z = gz_est - (wx * gy_est - wy * gx_est) * dt

        # Complementary filter alpha
        alpha = 0.85 if is_stationary else 0.995
        gx_est = alpha * g_gyro_x + (1.0 - alpha) * raw_ax
        gy_est = alpha * g_gyro_y + (1.0 - alpha) * raw_ay
        gz_est = alpha * g_gyro_z + (1.0 - alpha) * raw_az
        self.gravity = [gx_est, gy_est, gz_est]

        # Net linear acceleration after gravity subtraction
        lin_x = raw_ax - gx_est
        lin_y = raw_ay - gy_est
        lin_z = raw_az - gz_est

        self.linear_accel = [lin_x, lin_y, lin_z]

        # Velocity estimation
        ax_eff = lin_x if abs(lin_x) > 0.25 else 0.0
        ay_eff = lin_y if abs(lin_y) > 0.25 else 0.0

        if is_stationary and ax_eff == 0.0 and ay_eff == 0.0:
            self.velocity[0] *= 0.65
            self.velocity[1] *= 0.65
        else:
            self.velocity[0] = self.velocity[0] * 0.90 + ax_eff * dt
            self.velocity[1] = self.velocity[1] * 0.90 + ay_eff * dt

        return {
            "accel": {
                "x": raw_ax,
                "y": raw_ay,
                "z": raw_az
            },
            "linear_accel": {
                "x": lin_x,
                "y": lin_y,
                "z": lin_z
            },
            "velocity": {
                "x": self.velocity[0],
                "y": self.velocity[1]
            },
            "gyro": {
                "x": gyro_x,
                "y": gyro_y,
                "z": gyro_z
            }
        }


def init_mpu6050(i2c):
    """Scan the I2C bus for an MPU6050 sensor (addresses 0x68 or 0x69) and initialize it.

    :param i2c: Initialized I2C bus object.
    :type i2c: machine.I2C
    :return: An initialized MPU6050 instance, or None if not found.
    :rtype: MPU6050 or None
    """
    devices = i2c.scan()
    for addr in (0x68, 0x69):
        if addr in devices:
            try:
                return MPU6050(i2c, address=addr)
            except Exception as e:
                print(f"Initialization error for MPU6050 at {hex(addr)}:", e)
    return None