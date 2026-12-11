"""SensorSim: Universal hardware-independent sensor simulation."""

from sensorsim.environment import Environment2D, Obstacle
from sensorsim.gpio import PinMode, VirtualGPIO, decode_telemetry, encode_telemetry
from sensorsim.sensors import (
    BaseSensor,
    GasSensor,
    MotionSensor,
    SensorCommunicationError,
    SensorConfig,
    SensorRegistry,
    TemperatureSensor,
    UltrasonicSensor,
)

__all__ = [
    "BaseSensor",
    "Environment2D",
    "GasSensor",
    "MotionSensor",
    "Obstacle",
    "PinMode",
    "SensorCommunicationError",
    "SensorConfig",
    "SensorRegistry",
    "TemperatureSensor",
    "UltrasonicSensor",
    "VirtualGPIO",
    "decode_telemetry",
    "encode_telemetry",
]

__version__ = "0.1.0"
