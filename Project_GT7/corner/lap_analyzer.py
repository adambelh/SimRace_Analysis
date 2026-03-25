"""
Lap Analysis Module - Driving Pattern Detection

Analyzes GT7 telemetry CSV files to automatically detect and characterize
driving patterns including corners and braking zones.

This module implements algorithms to:
    - Detect braking zones from brake input and speed transitions
    - Identify corners from speed minima and vehicle dynamics
    - Extract track position data for visualization

Functions:
    detect_braking_zones_and_corners(csv_file_path) -> LapTelemetry
        Main function to analyze a lap file and return detected patterns

Algorithm:
    Braking Detection:
        - Monitors brake input (brake > 0%)
        - Tracks maximum brake application for the zone
        - Captures start position and timestamp
        - Ends zone when speed stabilizes (apex)
    
    Corner Detection:
        - Identifies speed minima (slow points in the lap)
        - Records apex speed (minimum speed through corner)
        - Captures position and timing
        - Uses threshold to avoid noise

This enables comparative analysis of cornering performance and
braking efficiency across different lap attempts.
"""

import csv
from lap_data import LapTelemetry, BrakingPoint, Corner

def detect_braking_zones_and_corners(csv_file_path: str) -> LapTelemetry:
    """Analyze CSV telemetry file to detect corners and braking zones.
    
    Processes a lap CSV file and automatically identifies:
    - Braking zones (where driver applies brake)
    - Corners (speed minima where turn happens)
    - Track position history
    
    Args:
        csv_file_path (str): Path to telemetry CSV file with columns:
            timestamp, speed_kmh, brake_percent, position_x, position_z
    
    Returns:
        LapTelemetry: Object containing positions and detected patterns
    """
    braking_zones = []
    corners = []
    positions_x = []
    positions_z = []

    braking_start_timestamp = 0.0
    braking_start_x = 0.0
    braking_start_z = 0.0
    max_brake = 0.0

    in_corner = False
    min_speed = float('inf')


    with open(csv_file_path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            timestamp = float(row["timestamp"])
            speed = float(row["speed_kmh"])
            brake = float(row["brake_percent"])
            pos_x = float(row["position_x"])
            pos_z = float(row["position_z"])

            positions_x.append(pos_x)
            positions_z.append(pos_z)

            if  brake > 0.0 and not in_corner:
                braking_start_timestamp = timestamp
                braking_start_x = pos_x
                braking_start_z = pos_z
                max_brake = brake
                in_corner = True
                min_speed = speed
                
            if in_corner:
                if speed < min_speed:
                    min_speed = speed
                if brake == 0.0 and speed > min_speed + 10:
                    corners.append(
                        Corner(
                           timestamp,
                            min_speed,
                            pos_x,
                            pos_z
                        )
                    )
                    braking_zones.append(
                        BrakingPoint(
                            braking_start_timestamp,
                            braking_start_x,
                            braking_start_z,
                            max_brake
                        )
                    )
                    in_corner = False
                    min_speed = float('inf')
                    max_brake = 0.0

    return LapTelemetry(positions_x, positions_z, braking_zones, corners)
