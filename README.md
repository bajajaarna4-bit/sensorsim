# SensorSim

**Universal hardware-independent sensor simulation framework for robotics, IoT, and embedded Python developers.**

## Features

- **2D Environment & Raycasting** (`Environment2D`, `Obstacle`)
- **Modular Sensors** (`UltrasonicSensor`, `TemperatureSensor`, `GasSensor`, `MotionSensor`) with deterministic seeded noise, drift, calibration bias, latency, and communication dropouts
- **Plugin Registry** (`SensorRegistry`) for custom sensors
- **Virtual GPIO & Serial Framing** (`VirtualGPIO`, `encode_telemetry`/`decode_telemetry` for Arduino/ESP32 UART simulation — simulates communication without executing actual firmware)

## Installation

```bash
pip install -e ".[dev]"
```

## License

MIT — see [LICENSE](LICENSE).
