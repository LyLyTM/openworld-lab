"""Tests for openworld_lab (exact Fractions, stdlib unittest)."""
import unittest
from fractions import Fraction

from openworld_lab import (
    GAP_EVF, GAP_EVF_AFTER, GAP_RVF, GAP_RVF_AFTER, GUIDED_EVF,
    GUIDED_RVF, failure_cases_per_model, gap_narrowing,
    gap_relative_readings, guidance_gain, joint_preservation_bounds,
    overall_gain_ceiling, preservation_asymmetry, rounding_interval,
    unconditional_preservation,
)


class TestOpenWorldLab(unittest.TestCase):
    def test_preservation_asymmetry(self):
        a = preservation_asymmetry()
        self.assertEqual(a["preserved_ratio"], Fraction(45, 19))
        self.assertEqual(a["failure_ratio"], Fraction(31, 5))  # 6.2x
        self.assertEqual(a["gap_points"], Fraction(52))

    def test_joint_bounds(self):
        b = joint_preservation_bounds()
        self.assertEqual(b["both_min"], Fraction(28, 100))
        self.assertEqual(b["both_max"], Fraction(38, 100))
        self.assertEqual(b["bg_only_min"], Fraction(52, 100))
        self.assertEqual(b["neither_max"], Fraction(10, 100))

    def test_unconditional_toy(self):
        self.assertEqual(unconditional_preservation(Fraction(1)),
                         Fraction(38, 100))
        self.assertEqual(unconditional_preservation(Fraction(1, 2)),
                         Fraction(19, 100))

    def test_guidance_rvf(self):
        g = guidance_gain(GUIDED_RVF)
        self.assertEqual(g["points"], Fraction(329, 10))
        self.assertEqual(g["relative"], Fraction(329, 263))
        self.assertEqual(g["error_cut"], Fraction(329, 737))
        self.assertEqual(g["residual_error"], Fraction(408, 10))

    def test_guidance_evf(self):
        g = guidance_gain(GUIDED_EVF)
        self.assertEqual(g["points"], Fraction(465, 10))
        self.assertEqual(g["relative"], Fraction(465, 299))
        self.assertEqual(g["error_cut"], Fraction(465, 701))
        self.assertEqual(g["residual_error"], Fraction(236, 10))

    def test_gap_narrowing_rvf(self):
        n = gap_narrowing(GAP_RVF, GAP_RVF_AFTER)
        self.assertEqual(n["closed_points"], Fraction(91, 10))
        self.assertEqual(n["closed_fraction"], Fraction(91, 139))
        self.assertEqual(n["residual_fraction"], Fraction(48, 139))

    def test_gap_narrowing_evf(self):
        n = gap_narrowing(GAP_EVF, GAP_EVF_AFTER)
        self.assertEqual(n["closed_points"], Fraction(142, 10))
        self.assertEqual(n["closed_fraction"], Fraction(71, 84))
        self.assertEqual(n["residual_fraction"], Fraction(13, 84))

    def test_overall_gain_ceiling_toy(self):
        gain = guidance_gain(GUIDED_RVF)["points"]
        self.assertEqual(overall_gain_ceiling(Fraction(1, 10), gain),
                         Fraction(329, 100))
        self.assertEqual(overall_gain_ceiling(Fraction(1, 2), gain),
                         Fraction(329, 20))

    def test_gap_relative_readings(self):
        r = gap_relative_readings(GAP_RVF, (Fraction(40), Fraction(80)))
        self.assertEqual(r[Fraction(40)]["familiar"], Fraction(539, 10))
        self.assertEqual(r[Fraction(40)]["relative"], Fraction(139, 400))
        self.assertEqual(r[Fraction(80)]["relative"], Fraction(139, 800))

    def test_rounding_intervals(self):
        lo, hi = rounding_interval(Fraction(90), 0)
        self.assertEqual((lo, hi), (Fraction(179, 2), Fraction(181, 2)))
        lo, hi = rounding_interval(Fraction(139, 10), 1)
        self.assertEqual(hi - lo, Fraction(1, 10))

    def test_failure_cases_per_model(self):
        self.assertEqual(failure_cases_per_model(), Fraction(20))


if __name__ == "__main__":
    unittest.main()
