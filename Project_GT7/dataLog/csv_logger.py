import csv
import os
from telemetry.data import TelemetryData

class CSVLogger:
    def __init__(self, filename="telemetry_log.csv"):   
        self.filename = filename
        self.fieldnames = [
            "timestamp",
            "lap_id",
            "speed_kmh",
            "throttle_percent",
            "brake_percent",
            "gear",
            "rpm",
            "position_x",
            "position_y",
            "position_z"
        ]
        self._file_exists = os.path.isfile(self.filename)

        self.file = open(self.filename, "a", newline="")
        self.writer = csv.DictWriter(self.file, fieldnames=self.fieldnames)

        if not self._file_exists:
            self.writer.writeheader()

    def log(self,  data : TelemetryData):
        """Log a TelemetryData instance"""
        row = {
            "timestamp": data.timestamp,  # Relative timestamp
            "lap_id": data.lap_count,
            "speed_kmh": data.speed_kmh,
            "throttle_percent": data.throttle_percent,
            "brake_percent": data.brake_percent,
            "gear": data.gear,
            "rpm": data.rpm,
            "position_x": data.position_x,
            "position_y": data.position_y,
            "position_z": data.position_z
        }
        self.writer.writerow(row)
        self.file.flush()

    def close(self):
        self.file.close()
