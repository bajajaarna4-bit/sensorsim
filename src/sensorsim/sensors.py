"""Modular sensors with Gaussian noise, drift, calibration bias, and fault injection."""

from __future__ import annotations

import random
import time
from dataclasses import dataclass
from typing import Any, Protocol, runtime_checkable

from sensorsim.environment import Environment2D


class SensorCommunicationError(RuntimeError):
    """Raised when a simulated sensor experiences a bus/UART dropout."""


@dataclass(frozen=True, slots=True)
class SensorConfig:
    """Noise, drift, calibration, latency, and fault parameters for a virtual sensor."""

    noise_std: float = 0.0
    drift_per_step: float = 0.0
    calibration_bias: float = 0.0
    dropout_prob: float = 0.0
    latency_ms: float = 0.0
    seed: int = 42


@runtime_checkable
class BaseSensor(Protocol):
    """Plugin interface for custom virtual sensors."""

    name: str

    def read(self, env: Environment2D, **kwargs: Any) -> float | bool:
        ...


class _StatefulSensor:
    def __init__(self, name: str, config: SensorConfig | None = None) -> None:
        self.name = name
        self.config = config or SensorConfig()
        self._rng = random.Random(self.config.seed)
        self._step = 0

    def _apply_effects(self, true_value: float, *, real_time: bool = False) -> float:
        self._step += 1
        if real_time and self.config.latency_ms > 0:
            time.sleep(self.config.latency_ms / 1000.0)
        if self.config.dropout_prob > 0 and self._rng.random() < self.config.dropout_prob:
            raise SensorCommunicationError(f"Simulated timeout on sensor {self.name!r}")
        noise = self._rng.gauss(0.0, self.config.noise_std) if self.config.noise_std > 0 else 0.0
        drift = self.config.drift_per_step * self._step
        return true_value + self.config.calibration_bias + drift + noise


class UltrasonicSensor(_StatefulSensor):
    """Simulates HC-SR04-style ultrasonic distance measurement in meters."""

    def read(
        self,
        env: Environment2D,
        *,
        x: float = 1.0,
        y: float = 1.0,
        heading_rad: float = 0.0,
        max_range: float = 4.0,
        real_time: bool = False,
    ) -> float:
        dist = env.raycast_distance(x, y, heading_rad, max_range=max_range)
        val = self._apply_effects(dist, real_time=real_time)
        return max(0.02, min(max_range, val))


class TemperatureSensor(_StatefulSensor):
    """Simulates ambient temperature sensor (Celsius)."""

    def read(self, env: Environment2D, *, real_time: bool = False) -> float:
        return self._apply_effects(env.ambient_temp_c, real_time=real_time)


class GasSensor(_StatefulSensor):
    """Simulates MQ-series gas concentration sensor (ppm)."""

    def read(self, env: Environment2D, *, real_time: bool = False) -> float:
        return max(0.0, self._apply_effects(env.gas_ppm, real_time=real_time))


class MotionSensor(_StatefulSensor):
    """Simulates PIR motion detection with optional false-trigger dropout/noise."""

    def read(self, env: Environment2D, *, real_time: bool = False) -> bool:
        if real_time and self.config.latency_ms > 0:
            time.sleep(self.config.latency_ms / 1000.0)
        if self.config.dropout_prob > 0 and self._rng.random() < self.config.dropout_prob:
            raise SensorCommunicationError(f"Simulated timeout on sensor {self.name!r}")
        return env.motion_detected


class SensorRegistry:
    """Plugin registry for custom sensor factories."""

    def __init__(self) -> None:
        self._factories: dict[str, type[Any]] = {
            "ultrasonic": UltrasonicSensor,
            "temperature": TemperatureSensor,
            "gas": GasSensor,
            "motion": MotionSensor,
        }

    def register(self, kind: str, cls: type[Any]) -> None:
        self._factories[kind] = cls

    def create(self, kind: str, name: str, config: SensorConfig | None = None) -> Any:
        if kind not in self._factories:
            raise KeyError(f"Unknown sensor kind: {kind!r}")
        return self._factories[kind](name, config)
