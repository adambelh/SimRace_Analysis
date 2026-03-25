"""
Modèles de données et parsing GT7
"""

import struct
import time
from typing import Optional
from telemetry.config import GT7Config

class TelemetryData:
    """Données de télémétrie GT7"""
    
    def __init__(self):
        # Mouvement
        self.speed_ms = 0.0
        self.position_x = 0.0
        self.position_y = 0.0
        self.position_z = 0.0
        
        # Moteur
        self.rpm = 0.0
        self.gear = 0
        
        # Contrôles (0.0 - 1.0)
        self.throttle = 0.0
        self.brake = 0.0
        
        # Course
        self.lap_count = 0
        self.fuel_level = 0.0
        
        # Timestamp
        self.timestamp = time.time()

        #flags (signed 16-bit int)
        self.flags = 0
        self.flag_status = {}
    
    @property
    def speed_kmh(self) -> float:
        """Vitesse en km/h"""
        return self.speed_ms * 3.6
    
    @property
    def speed_mph(self) -> float:
        """Vitesse en mph"""
        return self.speed_ms * 2.237
    
    @property
    def throttle_percent(self) -> float:
        """Accélérateur en %"""
        return self.throttle * 100
    
    @property
    def brake_percent(self) -> float:
        """Frein en %"""
        return self.brake * 100

class GT7DataParser:
    """Parser pour les données GT7"""
    
    def __init__(self):
        self.config = GT7Config()
    def parse(self, packet: bytes) -> Optional[TelemetryData]:
        """Parse un paquet déchiffré"""
        try:
            data = TelemetryData()
            
            # Mouvement
            data.speed_ms = self._read_float(packet, self.config.SPEED_OFFSET)
            data.position_x = self._read_float(packet, self.config.POSITION_X_OFFSET)
            data.position_y = self._read_float(packet, self.config.POSITION_Y_OFFSET)
            data.position_z = self._read_float(packet, self.config.POSITION_Z_OFFSET)
            
            # Moteur
            data.rpm = self._read_float(packet, self.config.RPM_OFFSET)
            data.gear = self._read_byte(packet, self.config.GEAR_OFFSET) & 0x0F
            
            # Contrôles
            data.throttle = self._read_byte(packet, self.config.THROTTLE_OFFSET) / 255.0
            data.brake = self._read_byte(packet, self.config.BRAKE_OFFSET) / 255.0
            
            # Course
            data.lap_count = self._read_short(packet, self.config.LAP_COUNT_OFFSET)
            data.fuel_level = self._read_float(packet, self.config.FUEL_OFFSET)

            # Flags (16-bit signed int)
            data.flags = self._read_short(packet, self.config.FLAGS_OFFSET)
            data.flag_status = self.interpret_flags(data.flags)
            
        
            return data
        except Exception as e:
            print(f"Error parsing packet: {e}")
        return None

    def _read_float(self, packet: bytes, offset: int) -> float:
        """Lit un float à l'offset"""
        return struct.unpack('<f', packet[offset:offset+4])[0]

    def _read_byte(self, packet: bytes, offset: int) -> int:
        """Lit un byte à l'offset"""
        return struct.unpack('<B', packet[offset:offset+1])[0]
    
    def _read_short(self, packet: bytes, offset: int) -> int:
        """Lit un short à l'offset"""
        return struct.unpack('<h', packet[offset:offset+2])[0]
    
    
    #------------------------------------------------------------------------------    
    #------------------------------------------------------------------------------

    def interpret_flags(self, flag_value: int) -> dict:
        return {
            "car_on_track": bool(flag_value & GT7Config.FLAG_CAR_ON_TRACK),
            "paused": bool(flag_value & GT7Config.FLAG_PAUSED),
            "loading": bool(flag_value & GT7Config.FLAG_LOADING),
            "in_gear": bool(flag_value & GT7Config.FLAG_IN_GEAR),
            "has_turbo": bool(flag_value & GT7Config.FLAG_HAS_TURBO),
            "rev_limit_alert": bool(flag_value & GT7Config.FLAG_REV_LIMIT_ALERT),
            "handbrake": bool(flag_value & GT7Config.FLAG_HANDBRAKE),
            "lights": bool(flag_value & GT7Config.FLAG_LIGHTS),
            "high_beams": bool(flag_value & GT7Config.FLAG_HIGH_BEAMS),
            "low_beams": bool(flag_value & GT7Config.FLAG_LOW_BEAMS),
            "asm": bool(flag_value & GT7Config.FLAG_ASM),
            "tcs": bool(flag_value & GT7Config.FLAG_TCS),
        }
    
