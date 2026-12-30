class DieStressValidator:
    """
    Validates die cavity and punch stress limits against tool steel/carbide
    yield strength and checks shrink-ring interference requirements.
    """

    def __init__(self, tool_materials: dict):
        self.tool_materials = tool_materials

    def validate_tooling(self, forming_pressure_mpa: float, tool_grade: str) -> dict:
        if tool_grade not in self.tool_materials:
            raise ValueError(f"Unknown tool grade: {tool_grade}")

        grade_info = self.tool_materials[tool_grade]
        yield_limit = grade_info["compressive_yield_mpa"]
        safety_factor = yield_limit / max(forming_pressure_mpa, 1.0)

        if safety_factor < 1.15:
            recommendation = "CRITICAL: Switch to Tungsten Carbide (WC-Co) + Dual Shrink Ring"
        elif safety_factor < 1.45:
            recommendation = "WARNING: Apply H13 Pre-stressed Shrink Ring (0.4% interference)"
        else:
            recommendation = f"SAFE: Standard single-case housing with {grade_info['recommended_coating']} coating"

        return {
            "tool_grade": tool_grade,
            "die_cavity_pressure_mpa": round(forming_pressure_mpa, 1),
            "tool_yield_limit_mpa": yield_limit,
            "safety_factor": round(safety_factor, 2),
            "engineering_action": recommendation
        }
