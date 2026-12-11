"""Unit and integration tests for SensorSim."""

import pytest

from sensorsim import (
    Environment2D,
    Obstacle,
    PinMode,
    SensorCommunicationError,
    SensorConfig,
    SensorRegistry,
    UltrasonicSensor,
    VirtualGPIO,
    decode_telemetry,
    encode_telemetry,
)


def test_seeded_ultrasonic_and_drift() -> None:
    env = Environment2D(width=10.0, height=10.0, obstacles=[Obstacle(5.0, 5.0, 0.5)])
    s1 = UltrasonicSensor("s1", SensorConfig(noise_std=0.02, drift_per_step=0.01, seed=99))
    s2 = UltrasonicSensor("s2", SensorConfig(noise_std=0.02, drift_per_step=0.01, seed=99))
    assert s1.read(env, x=2.0, y=5.0) == s2.read(env, x=2.0, y=5.0)


def test_fault_injection_and_registry() -> None:
    env = Environment2D()
    reg = SensorRegistry()
    temp = reg.create("temperature", "t1", SensorConfig(dropout_prob=1.0, seed=1))
    with pytest.raises(SensorCommunicationError):
        temp.read(env)


def test_virtual_gpio_and_serial_framing() -> None:
    gpio = VirtualGPIO()
    gpio.setup(4, PinMode.OUTPUT)
    gpio.write(4, 1.0)
    assert gpio.read(4) == 1.0

    frame = encode_telemetry("arduino-uno", {"temp_c": 23.5, "motion": False})
    decoded = decode_telemetry(frame)
    assert decoded["device"] == "arduino-uno"
    assert decoded["readings"]["temp_c"] == 23.5
