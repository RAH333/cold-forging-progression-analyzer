import numpy as np


class ColdHeadingProgression:
    """
    Calculates multi-station cold heading progression parameters,
    true strain, upset ratios, and forming loads (NAGFORM/NAGSIM logic).
    """

    def __init__(self, material_props: dict):
        self.K = material_props["strength_coefficient_K_mpa"]
        self.n = material_props["strain_hardening_exponent_n"]
        self.max_upset = material_props["max_allowable_upset_ratio"]
        self.max_reduction = material_props["max_area_reduction_per_pass"]

    def calculate_wire_cutoff(self, target_volume_mm3: float, wire_diameter_mm: float) -> dict:
        wire_area = np.pi * (wire_diameter_mm / 2.0) ** 2
        cutoff_length = target_volume_mm3 / wire_area
        upset_ratio = cutoff_length / wire_diameter_mm
        buckling_risk = upset_ratio > self.max_upset

        return {
            "wire_diameter_mm": round(wire_diameter_mm, 3),
            "cutoff_length_mm": round(cutoff_length, 3),
            "target_volume_mm3": round(target_volume_mm3, 2),
            "upset_ratio": round(upset_ratio, 2),
            "max_allowable_upset_ratio": self.max_upset,
            "buckling_risk": buckling_risk,
            "recommended_stations": 2 if buckling_risk else 1
        }

    def evaluate_station(self, station_num: int, operation: str, d_initial: float, d_final: float) -> dict:
        a_initial = np.pi * (d_initial / 2.0) ** 2
        a_final = np.pi * (d_final / 2.0) ** 2

        if operation == "extrusion":
            area_reduction = (a_initial - a_final) / a_initial
            true_strain = np.log(a_initial / a_final)
            limit_exceeded = area_reduction > self.max_reduction
            metric_label = f"Area Reduction: {area_reduction * 100:.1f}%"
        elif operation == "upsetting":
            area_increase = (a_final - a_initial) / a_initial
            true_strain = np.log(a_final / a_initial)
            limit_exceeded = true_strain > 0.85
            metric_label = f"Area Expansion: {area_increase * 100:.1f}%"
        else:
            raise ValueError("Operation must be 'extrusion' or 'upsetting'")

        # Hollomon flow stress equation: sigma = K * (epsilon ^ n)
        flow_stress_mpa = self.K * (max(true_strain, 0.01) ** self.n)
        # Forming pressure with friction/redundant work factor (~2.2x flow stress)
        forming_pressure_mpa = 2.2 * flow_stress_mpa
        forming_load_kn = (forming_pressure_mpa * max(a_initial, a_final)) / 1000.0

        return {
            "station": station_num,
            "operation": operation.capitalize(),
            "d_in_mm": round(d_initial, 2),
            "d_out_mm": round(d_final, 2),
            "true_strain": round(true_strain, 3),
            "metric": metric_label,
            "flow_stress_mpa": round(flow_stress_mpa, 1),
            "forming_pressure_mpa": round(forming_pressure_mpa, 1),
            "forming_load_kn": round(forming_load_kn, 2),
            "status": "FAIL - CRACK/FOLD RISK" if limit_exceeded else "PASS"
        }
