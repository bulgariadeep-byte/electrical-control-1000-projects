"""
المشروع 001: تحليل دائرة مقسم الجهد وتأثير التحميل (Loading Effect)
"""

def analyze_voltage_divider(v_in: float, r1: float, r2: float, r_load: float | None = None) -> dict:
    if r1 < 0 or r2 <= 0:
        raise ValueError("يجب أن تكون قيم المقاومات موجبة و R2 أكبر من الصفر.")

    v_unloaded = v_in * (r2 / (r1 + r2))
    i_unloaded_ma = (v_in / (r1 + r2)) * 1000.0

    if r_load is None:
        return {
            "V_in (V)": round(v_in, 4),
            "V_unloaded (V)": round(v_unloaded, 4),
            "V_loaded (V)": round(v_unloaded, 4),
            "Loading_Error (%)": 0.0,
            "I_total (mA)": round(i_unloaded_ma, 4),
        }

    if r_load <= 0:
        raise ValueError("مقاومة الحمل R_L يجب أن تكون أكبر من الصفر.")

    r_eq = (r2 * r_load) / (r2 + r_load)
    v_loaded = v_in * (r_eq / (r1 + r_eq))
    i_loaded_ma = (v_in / (r1 + r_eq)) * 1000.0
    error_pct = ((v_unloaded - v_loaded) / v_unloaded) * 100.0 if v_unloaded != 0 else 0.0

    return {
        "V_in (V)": round(v_in, 4),
        "R_eq (Ohm)": round(r_eq, 2),
        "V_unloaded (V)": round(v_unloaded, 4),
        "V_loaded (V)": round(v_loaded, 4),
        "Loading_Error (%)": round(error_pct, 2),
        "I_total (mA)": round(i_loaded_ma, 4),
    }


if __name__ == "__main__":
    scenarios = [
        ("1. بدون حمل (Open Circuit)", (10.0, 10_000, 10_000, None)),
        ("2. حمل شديد التحميل (R_L = R_2 = 10k)", (10.0, 10_000, 10_000, 10_000)),
        ("3. قاعدة 10 أضعاف (R_L = 100k)", (10.0, 10_000, 10_000, 100_000)),
        ("4. دقة عالية < 1% (R_L = 1M)", (10.0, 10_000, 10_000, 1_000_000)),
    ]

    print("=== المشروع 001: نتائج تحليل مقسم الجهد وتأثير التحميل ===")
    for title, params in scenarios:
        res = analyze_voltage_divider(*params)
        print(f"\n{title}:")
        for k, v in res.items():
            print(f"  - {k}: {v}")
