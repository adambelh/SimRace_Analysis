#!/usr/bin/env python3
"""
GT7 Telemetry Recording Service

This module provides the main recording engine for capturing telemetry data from
Gran Turismo 7. It orchestrates UDP network communication, packet decryption
(Salsa20), data parsing, and persistence (CSV/SQL).

Features:
    - Real-time 60Hz telemetry capture via UDP
    - Automatic Salsa20 decryption of packets
    - Multi-threaded recording loop
    - Dual persistence (CSV + SQLite)
    - Thread-safe access to latest telemetry data
    - Start/stop control for flexible operation

Example:
    recorder = GT7Recorder()
    recorder.start_recording()
    
    # Get live telemetry data
    telemetry = recorder.get_latest_telemetry()
    
    # Stop when done
    recorder.stop_recording()
"""

import threading
import time
from telemetry.decrypt import GT7Crypto
from telemetry.data import TelemetryData, GT7DataParser
from telemetry.network import GT7Network
from telemetry.display import GT7Display
from telemetry.config import GT7Config
from dataLog.sql_logger import SQLLogger
from dataLog.csv_logger import CSVLogger
from datetime import datetime


class GT7Recorder:
    """Main telemetry recording service for Gran Turismo 7.
    
    Handles the complete pipeline:
    1. UDP packet reception
    2. Salsa20 decryption
    3. Binary parsing to TelemetryData
    4. Logging to CSV/SQLite
    
    Thread-safe operation with background recording loop.
    """
    
    def __init__(self):
        """Initialize the GT7 telemetry recording service."""
        # Initialize components
        self.config = GT7Config()
        self.crypto = GT7Crypto()
        self.parser = GT7DataParser()
        self.network = GT7Network()
        self.display = GT7Display()
        self.csv_logger = None
        self.inSession = False
        
        # Store latest telemetry data for live access
        self.latest_telemetry = None
        self.telemetry_lock = threading.Lock()
        
        # Threading control
        self.recording_thread = None
        self.is_recording = False
        self.stop_event = threading.Event()
    # Connect to network
    def connect_to_network(self):
        """Connect to the GT7 telemetry network."""
        print(f"GT7 Telemetry Client ip : {self.config.IP_ADRESSE}")
        if not self.network.connect():
            self.display.on_error("Failed to connect to network")
            return False
        self.display.on_connection_changed(True)
        return True
   


    def start_recording(self):
        """Start the recording in a separate thread."""
        if self.is_recording:
            print("Recording is already in progress")
            return False
            
        if not self.connect_to_network():
            return False
            
        self.is_recording = True
        self.stop_event.clear()
        self.recording_thread = threading.Thread(target=self.recording_loop, daemon=True)
        self.recording_thread.start()
        print("Recording started in background thread")
        return True

    def stop_recording(self):
        """Stop the recording loop and clean up."""
        if not self.is_recording:
            print("Recording is not currently running")
            return
            
        print("Stopping recording...")
        self.is_recording = False
        self.stop_event.set()
        
        # Wait for the thread to finish (with timeout)
        if self.recording_thread and self.recording_thread.is_alive():
            self.recording_thread.join(timeout=5.0)
            
        print("Shutting down...")
        self.network.disconnect()
        self.display.on_connection_changed(False)

        if self.csv_logger is not None:
            self.csv_logger.close()

        self.inSession = False
        print("Recording stopped")

    def is_recording_active(self) -> bool:
        """Check if recording is currently active."""
        return bool(self.is_recording and self.recording_thread and self.recording_thread.is_alive())

    def get_latest_telemetry(self):
        """Get the most recent telemetry data."""
        with self.telemetry_lock:
            return self.latest_telemetry

    def toggle_recording(self, ip_address=None, port=None):
        """Toggle recording on/off. Single button."""
        # Update IP and port if provided
        if ip_address is not None:
            self.config.IP_ADRESSE = ip_address
            print(f"Updated IP address to: {ip_address}")
        
        if port is not None:
            self.config.TELEMETRY_PORT = port
            print(f"Updated telemetry port to: {port}")
        
        if self.is_recording_active():
            self.stop_recording()
            return {"status": "stopped", "message": "Recording stopped"}
        else:
            # If IP or port changed, we need to create a new network instance
            if ip_address is not None or port is not None:
                self.network = GT7Network()  # Create new network instance with updated config
            
            if self.start_recording():
                return {"status": "started", "message": f"Recording started on {self.config.IP_ADRESSE}:{self.config.TELEMETRY_PORT}"}
            else:
                return {"status": "error", "message": "Failed to start recording"}

    def recording_loop(self):
        """Main loop for receiving and processing telemetry data."""
        try:
            while self.is_recording and not self.stop_event.is_set():
                # Send heartbeat to keep connection alive
                if not self.network.send_heartbeat():
                    self.display.on_connection_changed(False)
                    break

                # Receive telemetry data
                encrypted_data = self.network.receive()
                if not encrypted_data:
                    print("No encrypted data received")
                    # Add small delay to prevent busy waiting
                    time.sleep(0.01)
                    continue

                # Decrypt the data
                decrypted_data = self.crypto.decrypt(encrypted_data)
                if not decrypted_data:
                    print("Failed to decrypt data")
                    continue

                # Parse the decrypted data
                telemetry = self.parser.parse(decrypted_data)
                if not telemetry:
                    print("Failed to parse telemetry data")
                    continue

                # Store latest telemetry data for live access
                with self.telemetry_lock:
                    self.latest_telemetry = telemetry

                # Display the telemetry data
                self.display.on_telemetry_data(telemetry)

                # Uncomment the following lines to enable SQL logging
                ########################################################################
                  #  Log telemetry data to SQL
                # logger = SQLLogger()
                # # ... your main loop ...
                # if telemetry:
                #     logger.log(telemetry)
                #     display.on_telemetry_data(telemetry)
                ########################################################################

                # Detect new session by lap count 0 for new session
                if (self.inSession and telemetry.lap_count == 0) or not self.inSession:
                    # New session detected
                    if self.csv_logger is not None:
                        self.csv_logger.close()
                    filename = f"gt7_{datetime.now().strftime('%d-%m-%H-%M')}.csv"
                    self.csv_logger = CSVLogger(f"csvLogs/{filename}")
                    self.inSession = True

                paused = bool(telemetry.flags & self.config.FLAG_PAUSED)
                lap = telemetry.lap_count

                if self.csv_logger and (not paused and lap > 0):
                    self.csv_logger.log(telemetry)
                else:
                    print("Game is paused, not logging data.")

                # Small delay to prevent excessive CPU usage
                time.sleep(0.001)
                
        except Exception as e:
            print(f"Error in recording loop: {e}")
        finally:
            # Cleanup when loop exits
            self.is_recording = False
            if self.csv_logger is not None:
                self.csv_logger.close()
            print("Recording loop ended")
