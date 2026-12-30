"""Print the audit tables for openworld-lab (exact Fractions)."""
from fractions import Fraction

from openworld_lab import (
    GAP_EVF, GAP_EVF_AFTER, GAP_RVF, GAP_RVF_AFTER, GUIDED_EVF,
    GUIDED_RVF, failure_cases_per_model, gap_narrowing,
    gap_relative_readings, guidance_gain, joint_preservation_bounds,
    overall_gain_ceiling, preservation_asymmetry, rounding_interval,
    unconditional_preservation,
)


def pct(fr):
    return f"{float(fr) * 100:.2f}%"


def main():
    a = preservation_asymmetry()
    print(f"Preserved bg/obj ratio {a['preserved_ratio']} "
          f"~ {float(a['preserved_ratio']):.2f}x; failure-rate ratio "
          f"{a['failure_ratio']} = {float(a['failure_ratio']):.1f}x; "
          f"gap {a['gap_points']} points")
    b = joint_preservation_bounds()
    print(f"Both preserved in [{pct(b['both_min'])}, {pct(b['both_max'])}]; "
          f"bg kept + object lost >= {pct(b['bg_only_min'])}; "
          f"neither <= {pct(b['neither_max'])}")
    print("Unconditional object preservation toy (reach rate r):")
    for r in (Fraction(1), Fraction(3, 4), Fraction(1, 2), Fraction(1, 4)):
        print(f"  r={r}: {pct(unconditional_preservation(r))}")
    for name, pair in (("RVF", GUIDED_RVF), ("EVF", GUIDED_EVF)):
        g = guidance_gain(pair)
        print(f"Guidance {name} {pair[0]} -> {pair[1]}: +{g['points']} pts, "
              f"relative {g['relative']} ~ {pct(g['relative'])}, "
              f"error cut {g['error_cut']} ~ {pct(g['error_cut'])}, "
              f"residual error {g['residual_error']}")
    for name, before, after in (("RVF", GAP_RVF, GAP_RVF_AFTER),
                                ("EVF", GAP_EVF, GAP_EVF_AFTER)):
        n = gap_narrowing(before, after)
        print(f"Gap {name} {before} -> {after}: closed "
              f"{n['closed_fraction']} ~ {pct(n['closed_fraction'])}, "
              f"residual {n['residual_fraction']} ~ {pct(n['residual_fraction'])}")
    gain = guidance_gain(GUIDED_RVF)["points"]
    print("Overall RVF gain ceiling toy if flagged failures are share f:")
    for f in (Fraction(1, 20), Fraction(1, 10), Fraction(1, 4), Fraction(1, 2)):
        print(f"  f={f}: +{float(overall_gain_ceiling(f, gain)):.2f} pts overall")
    print("Familiarity gap 13.9 RVF points, relative reading by base:")
    for u, r in gap_relative_readings(
            GAP_RVF, (Fraction(30), Fraction(50), Fraction(70))).items():
        print(f"  unfamiliar {u} -> familiar {r['familiar']}, "
              f"relative {pct(r['relative'])}")
    lo, hi = rounding_interval(Fraction(38), 0)
    print(f"Printed 38% means true value in [{lo}, {hi}); "
          f"flagged cases >100 over 5 models => >"
          f"{failure_cases_per_model()} per model if split evenly")


if __name__ == "__main__":
    main()
