"""
Communication réseau GT7
"""

import socket
from telemetry.config import GT7Config

class GT7Network:
    """UDP Network Manager"""
    
    def __init__(self):
        self.config = GT7Config()
        self.send_socket = None
        self.listen_socket = None
        self.connected = False
    
    def connect(self) -> bool:
        """Establish the connection"""
        try:
            # Sending socket (heartbeat)
            self.send_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            self.send_socket.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)

            # Listening socket (telemetry)
            self.listen_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            self.listen_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.listen_socket.bind(('', self.config.TELEMETRY_PORT))
            self.listen_socket.settimeout(self.config.SOCKET_TIMEOUT)
            
            self.connected = True
            return True
            
        except Exception as e:
            print(f"[ERROR] Connection failed: {e}")
            return False
    
    def disconnect(self):
        """Close the connection"""
        if self.send_socket:
            self.send_socket.close()
        if self.listen_socket:
            self.listen_socket.close()
        self.connected = False
    
    def send_heartbeat(self) -> bool:
        """Send a heartbeat"""
        if not self.connected:
            return False
        if self.send_socket is None:
            return False
        
        try:
            self.send_socket.sendto(b'A', (self.config.IP_ADRESSE, self.config.HEARTBEAT_PORT))
            return True
        except Exception:
            return False
    
    def receive(self):
        """Receive telemetry data"""
        if not self.connected or self.listen_socket is None:
            return None
        
        try:
            data, addr = self.listen_socket.recvfrom(4096)
            return data
        except socket.timeout:
            return None
        except Exception as e:
            print(f"Receive error: {e}")  # Debug print
            return None