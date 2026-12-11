"""Configurable 2D physical environment with raycasting for ultrasonic sensors."""

from __future__ import annotations

import math
from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class Obstacle:
    """Axis-aligned or circular obstacle in 2D space (meters)."""

    x: float
    y: float
    radius: float


@dataclass(slots=True)
class Environment2D:
    """2D world holding obstacles, ambient temperature, gas concentration, and motion."""

    width: float = 10.0
    height: float = 10.0
    ambient_temp_c: float = 22.0
    gas_ppm: float = 50.0
    motion_detected: bool = False
    obstacles: list[Obstacle] = field(default_factory=list)

    def raycast_distance(
        self,
        origin_x: float,
        origin_y: float,
        heading_rad: float,
        *,
        max_range: float = 4.0,
        step_m: float = 0.05,
    ) -> float:
        """Cast a ray from `(origin_x, origin_y)` along `heading_rad` to nearest obstacle/wall."""
        dx = math.cos(heading_rad)
        dy = math.sin(heading_rad)
        dist = 0.0
        while dist < max_range:
            dist += step_m
            px = origin_x + dx * dist
            py = origin_y + dy * dist
            if px <= 0.0 or px >= self.width or py <= 0.0 or py >= self.height:
                return min(dist, max_range)
            for obs in self.obstacles:
                if math.hypot(px - obs.x, py - obs.y) <= obs.radius:
                    return min(dist, max_range)
        return max_range
