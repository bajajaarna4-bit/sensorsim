# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-12-11

### Added
- Core simulation clock (`SimulationClock`) supporting real-time and accelerated modes.
- Configurable 2D environment (`Environment2D`) with walls, rectangular/circular obstacles, heat sources, gas sources, and moving entities.
- Virtual GPIO bus (`VirtualGPIOBus`) with digital, analog, and PWM pin support.
- Hardware-independent sensors: `UltrasonicSensor`, `TemperatureSensor`, `GasSensor`, and `MotionSensor`.
- Fault injection and signal degradation: Gaussian noise, linear drift, calibration bias, latency/delay buffer, and communication failure modes (`TIMEOUT`, `DROPOUT`, `STUCK`, `CORRUPTED`).
- Deterministic seeded RNG support across all sensors and noise/fault models.
- Plugin registry (`SensorRegistry` and `@register_sensor`) for custom sensor types.
- Simulated Arduino/ESP32 serial protocol framing (`SerialProtocolFramer`, `VirtualSerialPort`) with ASCII and binary frames.
- Robot obstacle avoidance demonstration in `examples/demo_robot_avoidance.py`.
