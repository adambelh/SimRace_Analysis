from lap_data import BrakingPoint, Corner, LapTelemetry
import math

def euclidean_distance(p1, p2) -> float:
    """Calculate Euclidean distance between two points (x, z)"""
    dx = p1.position_x - p2.position_x
    dz = p1.position_z - p2.position_z
    return math.sqrt(dx * dx + dz * dz)


class LapComparator:
    def __init__(self, reference: LapTelemetry, comparison: LapTelemetry):
        self.ref = reference
        self.comp = comparison

    def compare_braking_zones(self, margin_meters=10.0):
        comparisons = []

        for comp_point in self.comp.braking_zones:
            best_match = None
            min_distance = float('inf')

            # Find the closest reference braking zone (regardless of margin)
            for ref_point in self.ref.braking_zones:
                dist = euclidean_distance(ref_point, comp_point)
                if dist < min_distance:
                    best_match = ref_point
                    min_distance = dist

            # Validate if the closest match is within the margin
            within_margin = min_distance <= margin_meters if best_match else False

            comparisons.append({
                "comparison": comp_point,
                "reference": best_match,
                "delta_meters": round(min_distance, 2) if best_match else None,
                "within_margin": within_margin
            })

        return comparisons

    def compare_corner_speeds(self, margin_meters=20.0, speed_margin_kmh=7.0):
        comparisons = []

        for comp_corner in self.comp.corners:
            best_match = None
            min_distance = float('inf')

            for ref_corner in self.ref.corners:
                dist = euclidean_distance(ref_corner, comp_corner)
                if dist < min_distance:
                    best_match = ref_corner
                    min_distance = dist

            delta_speed = None
            if best_match:
                delta_speed = round(comp_corner.min_speed_kmh - best_match.min_speed_kmh, 2)

            comparisons.append({
                "comparison": comp_corner,
                "reference": best_match,
                "delta_speed_kmh": delta_speed,
                "delta_meters": round(min_distance, 2) if best_match else None,
                "within_margin": abs(delta_speed) <= speed_margin_kmh if delta_speed is not None else False
            })

        return comparisons
