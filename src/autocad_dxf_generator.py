import os
import ezdxf


def generate_die_insert_dxf(output_path: str, bore_diameter_mm: float, outer_diameter_mm: float, height_mm: float):
    """
    Generates an AutoCAD-compatible 2D cross-section DXF drawing of a cold heading die insert
    complete with centerlines, chamfered entry, and dimension annotations.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    doc = ezdxf.new("R2010")
    msp = doc.modelspace()

    # Create standard CAD layers
    doc.layers.add("PART_OUTLINE", color=7)
    doc.layers.add("CENTERLINE", color=1, linetype="CENTER")
    doc.layers.add("DIMENSIONS", color=3)

    r_in = bore_diameter_mm / 2.0
    r_out = outer_diameter_mm / 2.0
    chamfer = 1.5

    # Centerline
    msp.add_line((0, -5), (0, height_mm + 5), dxfattribs={"layer": "CENTERLINE"})

    # Right half cross-section profile
    right_profile = [
        (r_in + chamfer, 0),
        (r_out, 0),
        (r_out, height_mm),
        (r_in, height_mm),
        (r_in, chamfer),
        (r_in + chamfer, 0)
    ]
    msp.add_lwpolyline(right_profile, close=True, dxfattribs={"layer": "PART_OUTLINE"})

    # Left half mirrored cross-section profile
    left_profile = [(-x, y) for x, y in right_profile]
    msp.add_lwpolyline(left_profile, close=True, dxfattribs={"layer": "PART_OUTLINE"})

    # Add AutoCAD linear dimensions
    dim_bore = msp.add_linear_dim(
        base=(0, height_mm + 8),
        p1=(-r_in, height_mm),
        p2=(r_in, height_mm),
        dxfattribs={"layer": "DIMENSIONS"}
    )
    dim_bore.render()

    dim_od = msp.add_linear_dim(
        base=(0, -10),
        p1=(-r_out, 0),
        p2=(r_out, 0),
        dxfattribs={"layer": "DIMENSIONS"}
    )
    dim_od.render()

    doc.saveas(output_path)
    return output_path
