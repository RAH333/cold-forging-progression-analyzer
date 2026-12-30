import json
import pandas as pd
from src.progression_calculator import ColdHeadingProgression
from src.die_stress_validator import DieStressValidator
from src.autocad_dxf_generator import generate_die_insert_dxf


def run_simulation():
    with open("config/materials_and_tooling.json", "r") as f:
        config = json.load(f)

    # Example: M12 Hex Flange Automotive Bolt (3-Station Cold Heading Sequence)
    material_name = "AISI_4140_Alloy_Steel"
    material = config["workpiece_materials"][material_name]

    progression = ColdHeadingProgression(material)
    validator = DieStressValidator(config["tool_materials"])

    print(f"=== COLD FORGING PROGRESSION REPORT ({material_name}) ===\n")

    # 1. Wire Cutoff & Buckling Check
    cutoff = progression.calculate_wire_cutoff(target_volume_mm3=8450.0, wire_diameter_mm=11.8)
    print("1. Wire Cutoff & Upset Check:")
    for k, v in cutoff.items():
        print(f"   - {k}: {v}")

    # 2. Multi-Station Sequence Simulation
    stations = [
        progression.evaluate_station(1, "extrusion", d_initial=11.8, d_final=10.6),
        progression.evaluate_station(2, "upsetting", d_initial=11.8, d_final=16.2),
        progression.evaluate_station(3, "upsetting", d_initial=16.2, d_final=22.5),
    ]

    df_stations = pd.DataFrame(stations)
    print("\n2. Multi-Stage Forming Sequence:")
    print(df_stations.to_string(index=False))

    # 3. Die Cavity Stress & Shrink-Ring Validation (Peak Load Station 3)
    peak_pressure = df_stations["forming_pressure_mpa"].max()
    stress_report = validator.validate_tooling(peak_pressure, tool_grade="M2_High_Speed_Steel")
    print("\n3. Tooling Stress & Shrink-Ring Analysis (Peak Station):")
    for k, v in stress_report.items():
        print(f"   - {k}: {v}")

    # 4. Generate AutoCAD DXF Tooling Drawing for Station 1 Extrusion Die
    dxf_file = generate_die_insert_dxf(
        output_path="output/Station1_Extrusion_Die_Insert.dxf",
        bore_diameter_mm=10.6,
        outer_diameter_mm=42.0,
        height_mm=35.0
    )
    print(f"\n4. AutoCAD DXF Drawing Generated: {dxf_file}")


if __name__ == "__main__":
    run_simulation()
