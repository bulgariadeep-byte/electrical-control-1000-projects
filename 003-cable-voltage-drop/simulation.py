"""
المشروع 003: تحليل مقاومة الموصلات وهبوط الجهد في الكابلات (Conductor Resistance & Voltage Drop)
"""

import math


MATERIALS = {
    "copper": {"label": "نحاس (Cu)", "rho_20": 0.017241, "alpha_20": 0.00393},
    "aluminum": {"label": "ألومنيوم (Al)", "rho_20": 0.028264, "alpha_20": 0.00403},
}


def analyze_cable_voltage_drop(
    material: str = "copper",
    area_mm2: float = 16.0,
    length_m: float = 100.0,
    current_a: float = 40.0,
    v_nom: float = 400.0,
    phases: int = 3,
    pf: float = 0.85,
    temp_c: float = 45.0,
    reactance_ohm_per_km: float = 0.08,
) -> dict:
    if material not in MATERIALS:
        raise ValueError("المادة يجب أن تكون copper أو aluminum.")
    if area_mm2 <= 0 or length_m <= 0 or v_nom <= 0:
        raise ValueError("مساحة المقطع والطول والجهد الاسمي يجب أن تكون أكبر من الصفر.")
    if phases not in (1, 3):
        raise ValueError("عدد الأطوار يجب أن يكون 1 أو 3.")
    if not (0.0 < pf <= 1.0):
        raise ValueError("معامل القدرة يجب أن يكون بين 0 و 1.")

    mat = MATERIALS[material]
    r_20_total = mat["rho_20"] * (length_m / area_mm2)
    r_temp_total = r_20_total * (1.0 + mat["alpha_20"] * (temp_c - 20.0))

    r_per_km = (r_temp_total / length_m) * 1000.0
    x_per_km = reactance_ohm_per_km
    sin_theta = math.sqrt(max(0.0, 1.0 - pf * pf))

    factor = math.sqrt(3.0) if phases == 3 else 2.0
    v_drop = factor * current_a * (length_m / 1000.0) * (r_per_km * pf + x_per_km * sin_theta)
    v_drop_pct = (v_drop / v_nom) * 100.0
    v_receiving = max(0.0, v_nom - v_drop)

    r_phase_conductor = r_temp_total
    p_loss_w = (3.0 if phases == 3 else 2.0) * (current_a ** 2) * r_phase_conductor

    return {
        "Material": mat["label"],
        "Phases": f"{phases}-Phase",
        "Area (mm2)": area_mm2,
        "Length (m)": length_m,
        "Temp (C)": temp_c,
        "R_conductor_at_T (Ohm)": round(r_temp_total, 5),
        "V_drop (V)": round(v_drop, 3),
        "V_drop (%)": round(v_drop_pct, 3),
        "V_receiving (V)": round(v_receiving, 3),
        "P_loss (W)": round(p_loss_w, 2),
    }


if __name__ == "__main__":
    scenarios = [
        ("1. تغذية ثلاثية الطور 400V - نحاس 16mm2 بطول 100m وتيار 40A", ("copper", 16.0, 100.0, 40.0, 400.0, 3, 0.85, 45.0, 0.08)),
        ("2. خط طويل 250m بنفس المقطع 16mm2 - يوضح زيادة الهبوط", ("copper", 16.0, 250.0, 40.0, 400.0, 3, 0.85, 50.0, 0.08)),
        ("3. تكبير المقطع إلى 35mm2 لنفس الخط 250m - تحسن الهبوط", ("copper", 35.0, 250.0, 40.0, 400.0, 3, 0.85, 45.0, 0.075)),
        ("4. خط أحادي الطور 230V - نحاس 6mm2 بطول 60m وتيار 20A", ("copper", 6.0, 60.0, 20.0, 230.0, 1, 0.90, 40.0, 0.10)),
    ]

    print("=== المشروع 003: نتائج مقاومة الموصلات وهبوط الجهد في الكابلات ===")
    for title, params in scenarios:
        res = analyze_cable_voltage_drop(*params)
        print(f"\n{title}:")
        for k, v in res.items():
            print(f"  - {k}: {v}")
