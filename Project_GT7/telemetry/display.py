
import time
from telemetry.data import TelemetryData


class GT7Display:
    """Class to manage the display of telemetry data"""

    def __init__(self):
        self.packet_count = 0
        self.start_time = time.time()
        self.last_stats_display = 0
        self.last_detailed_display = 0
    
    def on_telemetry_data(self, data: TelemetryData):
        """Callback called for each telemetry packet"""
        self.packet_count += 1

        # Main real-time display (always updated)
        self._display_live_data(data)
        
        # Less frequent display
        # current_time = time.time()
        # if current_time - self.last_detailed_display >= 10.0:  # Every 10 seconds
        #     self._display_live_data(data)
        #     self.last_detailed_display = current_time
    
    def _display_live_data(self, data: TelemetryData):
        """Compact real-time display - same line updated"""

            # Compose flag summary (short active flags only)
        flags = data.flag_status
        flag_str = ""
        if flags.get("paused"): flag_str += "P"
        if flags.get("has_turbo"): flag_str += "T"
        if flags.get("tcs"): flag_str += "(TCS)"
        if flags.get("lights"): flag_str += "L"
        if flags.get("in_gear"): flag_str += "G"
        
        print(f"\r[SPEED] {data.speed_kmh:6.1f} km/h | "
              f"G:{data.gear} | "
              f"A:{data.throttle_percent:5.1f}% | "
              f"F:{data.brake_percent:5.1f}% | "
              f"RPM:{data.rpm:5.0f} | "
              f"L:{data.lap_count} | "
              f"FUEL:{data.fuel_level:4.1f}L | "
              f"FLAGS:{flag_str:5} |"
              f"#{self.packet_count} |", 
              end="", flush=True)
    
    def _display_detailed_stats(self, data: TelemetryData):
        """Detailed data - new line console"""
        print(f"\n\n[TELEMETRY] Details (#{self.packet_count})")
        print(f"   ├─ Position: X={data.position_x:.1f}, Y={data.position_y:.1f}, Z={data.position_z:.1f}")
        print(f"   ├─ Speed: {data.speed_kmh:.2f} km/h ({data.speed_ms:.2f} m/s)")
        print(f"   ├─ Controls: Accel={data.throttle:.3f}, Brake={data.brake:.3f}")
        print(f"   ├─ Engine: {data.rpm:.0f} RPM")
        print(f"   ├─ Fuel: {data.fuel_level:.2f}L")

        # Return to the main line that updates
        print(f"")
    
    def on_connection_changed(self, connected: bool):
        """Callback for connection changes"""
        status = "[OK] CONNECTED" if connected else "[FAIL] DISCONNECTED"
        print(f"\n[CONNECTION] Status: {status}")

    def on_error(self, error_message: str):
        """Callback for errors"""
        print(f"\n[ERROR] {error_message}")
