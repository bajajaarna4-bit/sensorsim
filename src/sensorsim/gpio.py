"""Virtual GPIO interface and Arduino/ESP32 serial protocol framing."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any


class PinMode(StrEnum):
    INPUT = "INPUT"
    OUTPUT = "OUTPUT"
    PWM = "PWM"


@dataclass(slots=True)
class VirtualGPIO:
    """Hardware-independent virtual GPIO bank."""

    modes: dict[int, PinMode] = field(default_factory=dict)
    values: dict[int, float] = field(default_factory=dict)

    def setup(self, pin: int, mode: PinMode) -> None:
        self.modes[pin] = mode
        self.values.setdefault(pin, 0.0)

    def write(self, pin: int, value: float) -> None:
        if self.modes.get(pin) not in (PinMode.OUTPUT, PinMode.PWM):
            raise ValueError(f"Pin {pin} is not configured as OUTPUT or PWM")
        self.values[pin] = float(value)

    def read(self, pin: int) -> float:
        return self.values.get(pin, 0.0)


def encode_telemetry(device_id: str, readings: dict[str, float | bool]) -> bytes:
    """Frame simulated sensor telemetry as newline-delimited JSON for UART/serial tests."""
    payload = {"device": device_id, "readings": readings}
    return (json.dumps(payload, separators=(",", ":")) + "\n").encode("utf-8")


def decode_telemetry(frame: bytes) -> dict[str, Any]:
    """Decode a simulated UART/serial telemetry frame."""
    return dict(json.loads(frame.decode("utf-8").strip()))
