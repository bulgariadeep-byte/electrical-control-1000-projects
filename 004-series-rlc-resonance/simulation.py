"""
المشروع 004: تحليل الرنين في الدوائر المتوالية RLC (Series RLC Resonance)
"""

import math


def analyze_series_rlc(
    r_ohm: float = 10.0,
    l_mh: float = 50.0,
    c_uf: float = 1.0,
    v_source_v: float = 10.0,
) -> dict:
    if r_ohm <= 0 or l_mh <= 0 or c_uf <= 0 or v_source_v < 0:
        raise ValueError("يجب أن تكون قيم R و L و C موجبة وجهد المصدر غير سالب.")

    l_h = l_mh * 1e-3
    c_f = c_uf * 1e-6
    f0 = 1.0 / (2.0 * math.pi * math.sqrt(l_h * c_f))
    omega0 = 2.0 * math.pi * f0
    xl0 = omega0 * l_h
    q_factor = (1.0 / r_ohm) * math.sqrt(l_h / c_f)
    bw = f0 / q_factor
    f_low = max(0.0, f0 - bw / 2.0)
    f_high = f0 + bw / 2.0
    i0_ma = (v_source_v / r_ohm) * 1000.0
    v_lc_res = q_factor * v_source_v

    return {
        "f0 (Hz)": round(f0, 2),
        "XL_at_f0 (Ohm)": round(xl0, 2),
        "Q_factor": round(q_factor, 3),
        "Bandwidth (Hz)": round(bw, 2),
        "f_low / f_high (Hz)": f"{round(f_low, 2)} / {round(f_high, 2)}",
        "I0_at_resonance (mA)": round(i0_ma, 2),
        "V_L_C_at_resonance (V)": round(v_lc_res, 2),
    }


if __name__ == "__main__":
    scenarios = [
        ("1. دائرة قياسية: R=10Ω, L=50mH, C=1µF, Vs=10V", (10.0, 50.0, 1.0, 10.0)),
        ("2. مقاومة أعلى (تخميد أكبر): R=50Ω, L=50mH, C=1µF, Vs=10V", (50.0, 50.0, 1.0, 10.0)),
        ("3. انتقائية عالية: R=5Ω, L=100mH, C=0.47µF, Vs=10V", (5.0, 100.0, 0.47, 10.0)),
        ("4. نطاق ترددي أوسع: R=100Ω, L=10mH, C=2.2µF, Vs=12V", (100.0, 10.0, 2.2, 12.0)),
    ]

    print("=== المشروع 004: نتائج الرنين في الدوائر المتوالية RLC ===")
    for title, params in scenarios:
        res = analyze_series_rlc(*params)
        print(f"\n{title}:")
        for k, v in res.items():
            print(f"  - {k}: {v}")
