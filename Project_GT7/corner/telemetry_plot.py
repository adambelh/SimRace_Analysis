import matplotlib.pyplot as plt
from lap_data import LapTelemetry

def plot_telemetry(reference_lap: LapTelemetry, comparison_lap: LapTelemetry = None): # type: ignore
    plt.figure(figsize=(12, 8))

    # Plot reference lap
    ref_z = [-z for z in reference_lap.positions_z]
    plt.plot(reference_lap.positions_x, ref_z, label="Ref Trajectory", color='gray', linewidth=1)

    for b in reference_lap.braking_zones:
        plt.scatter(b.position_x, -b.position_z, color='red', marker='s', label='Ref Braking Start')

    for c in reference_lap.corners:
        plt.scatter(c.position_x, -c.position_z, color='blue', marker='o', label='Ref Min Speed')

    # Plot comparison lap (if provided)
    if comparison_lap:
        comp_z = [-z for z in comparison_lap.positions_z]
        plt.plot(comparison_lap.positions_x, comp_z, label="Comp Trajectory", color='black', linestyle='--', linewidth=1)

        for b in comparison_lap.braking_zones:
            plt.scatter(b.position_x, -b.position_z, color='orange', marker='s', label='Comp Braking Start')

        for c in comparison_lap.corners:
            plt.scatter(c.position_x, -c.position_z, color='green', marker='o', label='Comp Min Speed')

    # Avoid duplicate legend labels
    handles, labels = plt.gca().get_legend_handles_labels()
    unique = dict(zip(labels, handles))
    plt.legend(unique.values(), unique.keys())

    plt.title("GT7 Braking Zones & Corner Min Speeds (Comparison)")
    plt.xlabel("Position X (meters)")
    plt.ylabel("Position Z (meters)")
    plt.grid(True)
    plt.tight_layout()
    plt.show()
