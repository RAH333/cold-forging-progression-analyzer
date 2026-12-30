
# Cold Forging Progression & Tooling Stress Analyzer

An engineering automation toolkit built in Python to validate **multi-stage cold heading progressions, true plastic strain limits, die-cavity stresses, and AutoCAD DXF die drawings**—mirroring commercial forming simulation workflows (**NAGFORM / NAGSIM**).

## Key Engineering Capabilities
* **Wire Cutoff & Buckling Check:** Computes slug volume, cutoff length, and upset ratio ($L/D$) to prevent column buckling during initial heading blows.
* **Multi-Station Forming Mechanics:** Evaluates area reduction (forward/backward extrusion) and upsetting expansion using the **Hollomon strain-hardening law** ($\sigma = K \varepsilon^n$).
* **Die Stress & Shrink-Ring Validation:** Compares peak forming pressures against **M2 HSS** and **Tungsten Carbide (WC-Co)** compressive yield limits to determine shrink-ring interference requirements and prevent longitudinal die cracking.
* **Automated AutoCAD DXF Generation:** Exports ready-to-open 2D cross-sectional die insert drawings (`.dxf`) with layers, centerlines, entry chamfers, and linear dimensions.

## Quick Start
```bash
pip install -r requirements.txt
python main.py
```

## Example Use Case: M12 Alloy Steel Hex Flange Fastener
Simulates a 3-blow cold heading sequence in **AISI 4140**, flags upset-ratio constraints, evaluates die cavity safety factors, and outputs `output/Station1_Extrusion_Die_Insert.dxf` for direct inspection in AutoCAD.


# cold-forging-progression-analyzer
cold forging progression design, metal flow/strain limits, die stress validation (mirroring NAGFORM/NAGSIM logic), and AutoCAD DXF tooling generation

```

cold-forging-progression-analyzer/
├── README.md
├── requirements.txt
├── config/
│   └── materials_and_tooling.json
├── src/
│   ├── __init__.py
│   ├── progression_calculator.py
│   ├── die_stress_validator.py
│   └── autocad_dxf_generator.py
├── main.py
└── output/
    └── (Generated progression reports & AutoCAD .dxf drawings appear here)
```
