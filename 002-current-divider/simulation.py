"""
المشروع 002: تحليل قانون كيرشوف للتيارات وتقسيم التيار (KCL & Current Divider)
"""


def analyze_current_divider(i_total_ma: float, r1: float, r2: float) -> dict:
    if r1 <= 0 or r2 <= 0:
        raise ValueError("يجب أن تكون قيم المقاومات المتوازية أكبر من الصفر.")

    r_total = r1 + r2
    r_parallel = (r1 * r2) / r_total
    i1_ma = i_total_ma * (r2 / r_total)
    i2_ma = i_total_ma * (r1 / r_total)
    v_node = (i_total_ma / 1000.0) * r_parallel
    p1_mw = ((i1_ma / 1000.0) ** 2) * r1 * 1000.0
    p2_mw = ((i2_ma / 1000.0) ** 2) * r2 * 1000.0

    return {
        "I_total (mA)": round(i_total_ma, 4),
        "R_parallel (Ohm)": round(r_parallel, 4),
        "V_node (V)": round(v_node, 4),
        "I1 (mA)": round(i1_ma, 4),
        "I2 (mA)": round(i2_ma, 4),
        "I1 + I2 (mA)": round(i1_ma + i2_ma, 4),
        "P1 (mW)": round(p1_mw, 4),
        "P2 (mW)": round(p2_mw, 4),
    }


if __name__ == "__main__":
    scenarios = [
        ("1. مثال الدرس: I=12mA, R1=3k, R2=6k", (12.0, 3_000, 6_000)),
        ("2. تحدي المشروع 002: I=100mA, R1=20, R2=80", (100.0, 20.0, 80.0)),
        ("3. فروع متساوية: I=50mA, R1=1k, R2=1k", (50.0, 1_000, 1_000)),
        ("4. نسبة عالية: I=24mA, R1=100, R2=900", (24.0, 100.0, 900.0)),
    ]

    print("=== المشروع 002: نتائج قانون كيرشوف للتيارات وتقسيم التيار ===")
    for title, params in scenarios:
        res = analyze_current_divider(*params)
        print(f"\n{title}:")
        for k, v in res.items():
            print(f"  - {k}: {v}")
