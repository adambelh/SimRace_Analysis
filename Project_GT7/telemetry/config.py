"""
Configuration GT7
"""

class GT7Config:
    """Configuration centralisée"""
    
    # Réseau
    #PORTS values from MacManley github
    HEARTBEAT_PORT = 33739
    TELEMETRY_PORT = 33740
    SOCKET_TIMEOUT = 2.0
    IP_ADRESSE = None     # Set at runtime by main.py - user's PS5 local network IP 
    
    # Crypto
    ENCRYPTION_KEY = b'Simulator Interface Packet GT7 ver 0.0\x00'[:32]
    XOR_CONSTANT = 0xDEADBEAF
    # XOR_CONSTANT = 0x5A488B42  # TEST: Alternative XOR constant for debugging
    MAGIC_NUMBER = 0x47375330
    
    # Paquet
    PACKET_SIZE = 296
    IV_OFFSET = 0x40
    
    # Offsets des données importantes
    SPEED_OFFSET = 0x4C
    RPM_OFFSET = 0x3C
    GEAR_OFFSET = 0x90
    THROTTLE_OFFSET = 0x91
    BRAKE_OFFSET = 0x92
    POSITION_X_OFFSET = 0x04
    POSITION_Y_OFFSET = 0x08
    POSITION_Z_OFFSET = 0x0C
    LAP_COUNT_OFFSET = 0x74
    FUEL_OFFSET = 0x44
    # flags game and car details
    # flags are stored in a signed 16-bit int at offset 0x8E
    FLAGS_OFFSET = 0x8E
    # FLAGS_OFFSET = 0xE6  # TEST: Alternative offset for debugging
    # NOTE: Offset not validated against live telemetry - used only for pause detection during recording

    # Flags constants
    FLAG_CAR_ON_TRACK = 1 << 0
    FLAG_PAUSED = 1 << 1
    FLAG_LOADING = 1 << 2
    FLAG_IN_GEAR = 1 << 3
    FLAG_HAS_TURBO = 1 << 4
    FLAG_REV_LIMIT_ALERT = 1 << 5
    FLAG_HANDBRAKE = 1 << 6
    FLAG_LIGHTS = 1 << 7
    FLAG_HIGH_BEAMS = 1 << 8
    FLAG_LOW_BEAMS = 1 << 9
    FLAG_ASM = 1 << 10
    FLAG_TCS = 1 << 11