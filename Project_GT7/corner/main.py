import sys
import os
from lap_analyzer import detect_braking_zones_and_corners
from lap_comparator import LapComparator
from telemetry_plot import plot_telemetry

#Test files : python main.py csvLogs/gt7_24-06-16-40.csv csvLogs/gt7_23-06-11-50.csv

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  > Single Lap:     python main.py <lap_file.csv>")
        print("  > Lap Comparison: python main.py <ref_lap.csv> <comp_lap.csv>")
        return

    # Build paths relative to the project (.. for one level up if needed)
    base_dir = os.path.dirname(os.path.abspath(__file__))
    lap_paths = [os.path.normpath(os.path.join(base_dir, '..', arg)) for arg in sys.argv[1:]]

    if len(lap_paths) == 1:
        # Single Lap Mode
        csv_file = lap_paths[0]
        lap = detect_braking_zones_and_corners(csv_file)

        print("\n[CORNERS] Detected Corners:")
        for i, c in enumerate(lap.corners, 1):
            print(f"Corner {i}:")
            print(f"  Timestamp     : {c.timestamp:.3f} s")
            print(f"  Min Speed     : {c.min_speed_kmh:.1f} km/h")
            print(f"  Position (x,z): ({c.position_x:.2f}, {c.position_z:.2f})\n")

        plot_telemetry(lap)

    elif len(lap_paths) == 2:
        # Lap Comparison Mode
        ref_file, comp_file = lap_paths
        ref_lap = detect_braking_zones_and_corners(ref_file)
        comp_lap = detect_braking_zones_and_corners(comp_file)

        comparator = LapComparator(ref_lap, comp_lap)

        # Braking Point Comparison
        print("\n[BRAKING] Braking Point Comparison:")
        for i, result in enumerate(comparator.compare_braking_zones(), 1):
            ref = result["reference"]
            comp = result["comparison"]
            delta = result["delta_meters"]
            in_margin = result["within_margin"]
            marker = "[OK]" if in_margin else "[FAIL]"
            if ref:
                print(f"Braking {i}: DDistance = {delta} m {marker}")
            else:
                print(f"Braking {i}: No match found")

        # Corner Speed Comparison
        print("\n[CORNERS] Corner Speed Comparison:")
        for i, result in enumerate(comparator.compare_corner_speeds(), 1):
            ref = result["reference"]
            comp = result["comparison"]
            delta = result['delta_speed_kmh']
            dist = result['delta_meters']
            in_margin = result["within_margin"]
            marker = "[OK]" if in_margin else "[FAIL]"
            if ref:
                print(f"Corner {i}: DSpeed = {delta} km/h | DDist = {dist} m {marker}")
            else:
                print(f"Corner {i}: No match found")

        # Visualize both laps together
        plot_telemetry(ref_lap, comp_lap)

    else:
        print("[ERROR] Too many arguments. Provide 1 or 2 CSV files only.")


if __name__ == "__main__":
    main()
