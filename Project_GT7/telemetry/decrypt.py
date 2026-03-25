"""
GT7 Packet Decryption Service

Handles decryption of Gran Turismo 7 telemetry packets using Salsa20 cipher.

The GT7 console sends encrypted UDP packets at 60Hz. Each packet (296 bytes)
contains telemetry data encrypted with a fixed Salsa20 key. This module:

1. Extracts the IV (nonce initialization vector) from packet bytes 168-172
2. Derives the Salsa20 nonce using XOR: nonce = (iv ⊕ 0xDEADBEAF) || iv
3. Decrypts the full packet using PyCryptodome's Salsa20
4. Returns raw bytes ready for binary parsing

Protocol Reference:
    https://github.com/MacManley/gt7-udp - Original UDP protocol reverse engineering

Cryptography:
    - Cipher: Salsa20 stream cipher (RFC 7539)
    - Key: Fixed 32-byte key per GT7 game version
    - Nonce: Derived from packet IV and XOR constant
    - Packet Size: 296 bytes @ 60Hz frequency
"""

import struct
from telemetry.config import GT7Config

class GT7Crypto:
    """Service for decrypting GT7 Salsa20 encrypted telemetry packets.
    
    Attributes:
        config (GT7Config): Configuration containing encryption parameters
        _salsa20: Reference to PyCryptodome Salsa20 cipher class
    """
    
    
    def __init__(self):
        self.config = GT7Config()
        self._salsa20 = self._init_salsa20()
    
    def _init_salsa20(self):
        """Initialise Salsa20"""
        try:
            from Crypto.Cipher import Salsa20
            return Salsa20
        except ImportError:
            print("[ERROR] Missing: pip install pycryptodome")
            return None
    
    def decrypt(self, encrypted_data: bytes):
        """Déchiffre un paquet GT7"""
        if not self._salsa20:
            return None
        
        if len(encrypted_data) != self.config.PACKET_SIZE:
            return None
        
        try:
            # Extraction du nonce (méthode MacManley)
            iv1 = struct.unpack('<I', encrypted_data[self.config.IV_OFFSET:self.config.IV_OFFSET+4])[0]
            iv2 = iv1 ^ self.config.XOR_CONSTANT
            nonce = iv2.to_bytes(4, 'little') + iv1.to_bytes(4, 'little')
            
            # Déchiffrement
            cipher = self._salsa20.new(key=self.config.ENCRYPTION_KEY, nonce=nonce)
            decrypted = cipher.decrypt(encrypted_data)
            
            # Vérification magic number
            magic = struct.unpack('<I', decrypted[0:4])[0]
            if magic == self.config.MAGIC_NUMBER:
                return decrypted
            
        except Exception:
            pass
        
        return None