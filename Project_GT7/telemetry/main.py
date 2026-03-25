#!/usr/bin/env python3
"""
main.py

"""

from decrypt import GT7Crypto
from data import TelemetryData, GT7DataParser
from network import GT7Network
from display import GT7Display
from config import GT7Config
from dataLog.sql_logger import SQLLogger
from dataLog.csv_logger import CSVLogger
from datetime import datetime


def main():
    """Fonction principale"""
    # User must provide PS5 IP for live recording
    ps5_ip = input("Enter your PS5 local IP address (e.g., 192.168.1.100): ").strip()
    if not ps5_ip:
        print("[ERROR] PS5 IP address required to start recording")
        return 1
    
    # Initialize components
    config = GT7Config()
    config.IP_ADRESSE = ps5_ip
    print(f"[OK] Connecting to PS5 at {ps5_ip}...")
    
    crypto = GT7Crypto()
    parser = GT7DataParser()
    network = GT7Network()
    display = GT7Display()

    # Connect to network
    if not network.connect():
        display.on_error("Failed to connect to network")
        return 1

    display.on_connection_changed(True)

    csv_logger = None
    inSession = False

    try:
        while True:
            # Send heartbeat to keep connection alive
            if not network.send_heartbeat():
                display.on_connection_changed(False)
                break

            # Receive telemetry data
            encrypted_data = network.receive()
            if not encrypted_data:
                print("No encrypted data received")
                continue

            # Decrypt the data
            decrypted_data = crypto.decrypt(encrypted_data)
            #print(f"Decrypted data: {decrypted_data.hex() if decrypted_data else 'None'}")
            if not decrypted_data:
                print("Failed to decrypt data")
                continue

            # Parse the decrypted data
            telemetry = parser.parse(decrypted_data)
            if not telemetry:
                print("Failed to parse telemetry data")
                continue

            # Display the telemetry data
            display.on_telemetry_data(telemetry)
            

              #  Log telemetry data to SQL
            # logger = SQLLogger()
            # # ... your main loop ...
            # if telemetry:
            #     logger.log(telemetry)
            #     display.on_telemetry_data(telemetry)

         
            # Detect new session by lap count 0 for new session
            if (inSession and telemetry.lap_count == 0) or not inSession:
                # New session detected
                if csv_logger is not None:
                    csv_logger.close()
                filename = f"gt7_{datetime.now().strftime('%d-%m-%H-%M')}.csv"
                csv_logger = CSVLogger(f"csvLogs/{filename}")
                inSession = True

            paused = bool(telemetry.flags & GT7Config.FLAG_PAUSED)
            lap = telemetry.lap_count

            if csv_logger and (not paused and lap > 0):
                csv_logger.log(telemetry)
            else:
                print("Game is paused, not logging data.")
           


    except KeyboardInterrupt:
        print("\nShutting down...")
    finally:
        network.disconnect()
        display.on_connection_changed(False)
        if csv_logger is not None:
            csv_logger.close()
        inSession = False



    return 0




if __name__ == "__main__":
    exit(main())