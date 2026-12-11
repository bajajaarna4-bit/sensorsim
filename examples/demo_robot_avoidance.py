"""Runnable demo: 2D robot avoiding obstacles using virtual ultrasonic sensors & GPIO."""

from __future__ import annotations

import math

from sensorsim import (
    Environment2D,
    Obstacle,
    PinMode,
    SensorConfig,
    UltrasonicSensor,
    VirtualGPIO,
    encode_telemetry,
)


def main() -> None:
    env = Environment2D(
        width=10.0,
        height=10.0,
        obstacles=[Obstacle(x=3.0, y=5.0, radius=0.6), Obstacle(x=6.0, y=5.5, radius=0.8)],
    )
    sonar = UltrasonicSensor("front_sonar", SensorConfig(noise_std=0.01, seed=7))
    gpio = VirtualGPIO()
    gpio.setup(12, PinMode.OUTPUT)  # Left motor
    gpio.setup(13, PinMode.OUTPUT)  # Right motor

    x, y, heading = 1.0, 5.0, 0.0
    turns = 0
    for step in range(25):
        dist = sonar.read(env, x=x, y=y, heading_rad=heading)
        if dist < 1.0:
            heading += math.pi / 4.0
            turns += 1
            gpio.write(12, 0.2)
            gpio.write(13, 0.8)
        else:
            x += 0.25 * math.cos(heading)
            y += 0.25 * math.sin(heading)
            gpio.write(12, 1.0)
            gpio.write(13, 1.0)
        if step % 5 == 0:
            frame = encode_telemetry("esp32-bot", {"dist_m": round(dist, 3), "turns": turns})
            print(frame.decode("utf-8").strip())

    print(f"Final pose: x={x:.2f}, y={y:.2f}, turns={turns}")


if __name__ == "__main__":
    main()
