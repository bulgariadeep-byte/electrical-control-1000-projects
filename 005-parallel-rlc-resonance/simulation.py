"""
المشروع 005: تحليل الرنين في الدوائر المتوازية RLC (Parallel RLC Resonance)
"""

import math


def analyze_parallel_rlc(
    r_ohm: float = 1000.0,
    l_mh: float = 50.0,
    c_uf: float = 1.0,
    v_source_v: float = 10.0,
) -> dict:
    if r_ohm <= 0 or l_mh <= 0 or c_uf <= 0 or v_source_v < 0:
        raise ValueError("يجب أن تكون قيم R و L و C موجبة وجهد المصدر غير سالب.")

    l_h = l_mh * 1e-3
    c_f = c_uf * 1e-6
    f0 = 1.0 / (2.0 * math.pi * math.sqrt(l_h * c_f))
    q_factor = r_ohm * math.sqrt(c_f / l_h)
    bw = f0 / q_factor
    f_low = max(0.0, f0 - bw / 2.0)
    f_high = f0 + bw / 2.0
    ir_ma = (v_source_v / r_ohm) * 1000.0
    ilc_ma = q_factor * ir_ma

    return {
        "f0 (Hz)": round(f0, 2),
        "Z0_at_resonance (Ohm)": round(r_ohm, 2),
        "Q_factor": round(q_factor, 3),
        "Bandwidth (Hz)": round(bw, 2),
        "f_low / f_high (Hz)": f"{round(f_low, 2)} / {round(f_high, 2)}",
        "IR_source_at_f0 (mA)": round(ir_ma, 3),
        "IL_IC_branch_at_f0 (mA)": round(ilc_ma, 3),
    }


if __name__ == "__main__":
    scenarios = [
        ("1. دائرة متوازية قياسية: R=1kΩ, L=50mH, C=1µF, Vs=10V", (1000.0, 50.0, 1.0, 10.0)),
        ("2. مقاومة أعلى (Q أعلى): R=5kΩ, L=50mH, C=1µF, Vs=10V", (5000.0, 50.0, 1.0, 10.0)),
        ("3. انتقائية عالية: R=10kΩ, L=100mH, C=0.47µF, Vs=10V", (10000.0, 100.0, 0.47, 10.0)),
        ("4. نطاق ترددي أوسع: R=220Ω, L=10mH, C=2.2µF, Vs=12V", (220.0, 10.0, 2.2, 12.0)),
    ]

    print("=== المشروع 005: نتائج الرنين في الدوائر المتوازية RLC ===")
    for title, params in scenarios:
        res = analyze_parallel_rlc(*params)
        print(f"\n{title}:")
        for k, v in res.items():
            print(f"  - {k}: {v}")
