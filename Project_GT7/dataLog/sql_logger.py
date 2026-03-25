import sqlite3
from telemetry.data import TelemetryData
from .datalogger import BaseLogger

class SQLLogger(BaseLogger):
    def __init__(self, db_path="telemetry.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS telemetry (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp REAL,
                speed_ms REAL,
                position_x REAL,
                position_y REAL,
                position_z REAL,
                rpm REAL,
                gear INTEGER,
                throttle REAL,
                brake REAL,
                lap_count INTEGER
            )
        """)
        conn.commit()
        conn.close()

    def log(self, data: TelemetryData):
        
            conn = sqlite3.connect(self.db_path)
            c = conn.cursor()
            c.execute("""
                INSERT INTO telemetry (
                    timestamp, speed_ms, position_x, position_y, position_z,
                    rpm, gear, throttle, brake, lap_count
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                data.timestamp, data.speed_ms, data.position_x, data.position_y, data.position_z,
                data.rpm, data.gear, data.throttle, data.brake, data.lap_count
            ))
            conn.commit()
            conn.close()