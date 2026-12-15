"""
المشروع 006: مقارنة التوصيل النجمي والمثلثي ثلاثي الطور (Star & Delta 3-Phase)
"""

import math


def analyze_star_delta_balanced(
    v_line_v: float = 400.0,
    z_star_ohm: float = 20.0,
    z_delta_ohm: float = 60.0,
    pf: float = 0.85,
) -> dict:
    if v_line_v <= 0 or z_star_ohm <= 0 or z_delta_ohm <= 0:
        raise ValueError("يجب أن تكون قيم الجهد والممانعة موجبة.")
    pf_clamped = min(1.0, max(0.05, pf))
    v_phase_star = v_line_v / math.sqrt(3.0)
    i_phase_star = v_phase_star / z_star_ohm
    i_line_star = i_phase_star

    v_phase_delta = v_line_v
    i_phase_delta = v_phase_delta / z_delta_ohm
    i_line_delta = math.sqrt(3.0) * i_phase_delta

    p_total_star_w = math.sqrt(3.0) * v_line_v * i_line_star * pf_clamped
    p_total_delta_w = math.sqrt(3.0) * v_line_v * i_line_delta * pf_clamped

    return {
        "V_phase_Star (V)": round(v_phase_star, 2),
        "I_line_Star (A)": round(i_line_star, 3),
        "P_total_Star (W)": round(p_total_star_w, 2),
        "V_phase_Delta (V)": round(v_phase_delta, 2),
        "I_phase_Delta (A)": round(i_phase_delta, 3),
        "I_line_Delta (A)": round(i_line_delta, 3),
        "P_total_Delta (W)": round(p_total_delta_w, 2),
        "Power_Ratio_Delta_to_Star": round(p_total_delta_w / max(1e-9, p_total_star_w), 2),
    }


if __name__ == "__main__":
    scenarios = [
        ("1. مقارنة قياسية: VL=400V, ZY=20Ω, ZΔ=60Ω, PF=0.85", (400.0, 20.0, 60.0, 0.85)),
        ("2. نفس الممانعة لكل طور (Z=30Ω) لإيضاح نسبة 1:3", (400.0, 30.0, 30.0, 0.85)),
        ("3. شبكة صناعية 415V بحمل أعلى: ZY=15Ω, ZΔ=45Ω, PF=0.90", (415.0, 15.0, 45.0, 0.90)),
        ("4. جهد توزيع 380V بمعامل قدرة 0.80: ZY=25Ω, ZΔ=75Ω", (380.0, 25.0, 75.0, 0.80)),
    ]

    print("=== المشروع 006: نتائج التوصيل النجمي والمثلثي ثلاثي الطور ===")
    for title, params in scenarios:
        res = analyze_star_delta_balanced(*params)
        print(f"\n{title}:")
        for k, v in res.items():
            print(f"  - {k}: {v}")
