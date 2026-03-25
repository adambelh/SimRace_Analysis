"""
Data Models for Lap Telemetry Analysis

Defines the core data structures for representing lap information extracted
from GT7 telemetry CSV files, including driving patterns, corners, and
braking zones.

Classes:
    BrakingPoint: Represents a detected braking zone in the lap
    Corner: Represents a detected corner/turn in the lap
    LapTelemetry: Complete lap data with positions and detected patterns
"""

from dataclasses import dataclass

@dataclass
class BrakingPoint:
    """Detected braking zone in a lap.
    
    Attributes:
        timestamp (float): Relative time in lap (seconds)
        position_x (float): X coordinate on track (meters)
        position_z (float): Z coordinate on track (meters)
        max_brake (float): Maximum brake input during zone (0-1 or 0-255)
    """
    timestamp: float
    position_x: float
    position_z: float
    max_brake: float

@dataclass
class Corner:
    """Detected corner/Turn in a lap.
    
    Attributes:
        timestamp (float): Time of minimum speed (apex) in lap (seconds)
        min_speed_kmh (float): Minimum speed through corner (km/h)
        position_x (float): X coordinate at corner apex (meters)
        position_z (float): Z coordinate at corner apex (meters)
    """
    timestamp: float
    min_speed_kmh: float
    position_x: float
    position_z: float

@dataclass
class LapTelemetry:
    """Complete telemetry data for a single lap.
    
    Contains track position history and automatically detected driving
    patterns (corners, braking zones).
    
    Attributes:
        positions_x (list[float]): Track X coordinates for entire lap
        positions_z (list[float]): Track Z coordinates for entire lap
        braking_zones (list[BrakingPoint]): Detected braking points
        corners (list[Corner]): Detected corners/turns
    """
    positions_x: list[float]
    positions_z: list[float]
    braking_zones: list[BrakingPoint]
    corners: list[Corner]
