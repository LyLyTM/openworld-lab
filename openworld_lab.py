"""Exact-Fraction audit of the arXiv:2612.45474 abstract.

Towards Open-World Video World Models (Amol Harsh et al., submitted
28 Dec 2026): five open-weight video world models orbit a camera 360
degrees around an object from one input image + caption, familiar vs
unfamiliar objects, scored by Reference-View Fidelity (RVF) and
Expected-View Fidelity (EVF). Background preserved in 90% of reached
views, object in only 38%. Familiar beats unfamiliar by 13.9 RVF /
16.8 EVF points. A training-free 3D guidance method, evaluated on more
than 100 flagged failure cases, improves RVF 26.3 -> 59.2 and EVF
29.9 -> 76.4, narrowing the familiarity gap to 4.8 RVF / 2.6 EVF.

The abstract gives no absolute familiar/unfamiliar scores for the main
benchmark, no reached-view denominator or reach rate, no per-model
breakdown, no exact failure-case count, no confidence intervals, and
no guidance compute cost. Everything here is exact rational arithmetic
on the reported numbers plus clearly-labelled toy models.
"""
from fractions import Fraction

MODELS = 5
ORBIT_DEGREES = 360
BG_PRESERVED = Fraction(90, 100)      # of reached views
OBJ_PRESERVED = Fraction(38, 100)     # of reached views
GAP_RVF = Fraction(139, 10)           # familiar - unfamiliar, points
GAP_EVF = Fraction(168, 10)
GUIDED_RVF = (Fraction(263, 10), Fraction(592, 10))   # before, after
GUIDED_EVF = (Fraction(299, 10), Fraction(764, 10))
GAP_RVF_AFTER = Fraction(48, 10)
GAP_EVF_AFTER = Fraction(26, 10)
FAILURE_CASES_LOWER_BOUND = 100       # "more than 100 flagged"


def preservation_asymmetry():
    """Background vs object: preservation ratio and failure-rate ratio."""
    return {
        "preserved_ratio": BG_PRESERVED / OBJ_PRESERVED,
        "failure_ratio": (1 - OBJ_PRESERVED) / (1 - BG_PRESERVED),
        "gap_points": (BG_PRESERVED - OBJ_PRESERVED) * 100,
    }


def joint_preservation_bounds():
    """Frechet bounds from the two marginals alone (same reached views).

    Both preserved lies in [max(0, p+q-1), min(p, q)]; background kept
    while object lost is at least p - q.
    """
    p, q = BG_PRESERVED, OBJ_PRESERVED
    return {
        "both_min": max(Fraction(0), p + q - 1),
        "both_max": min(p, q),
        "bg_only_min": p - q,
        "neither_max": 1 - p,
    }


def unconditional_preservation(reach_rate):
    """Toy: 'reached views' conditions on success reaching the view.

    If only a fraction r of target views is reached, unconditional
    object preservation is 0.38 * r. The abstract never states r.
    """
    return OBJ_PRESERVED * reach_rate


def guidance_gain(before_after):
    before, after = before_after
    return {
        "points": after - before,
        "relative": (after - before) / before,
        "error_cut": (after - before) / (100 - before),
        "residual_error": 100 - after,
    }


def gap_narrowing(gap_before, gap_after):
    return {
        "closed_points": gap_before - gap_after,
        "closed_fraction": (gap_before - gap_after) / gap_before,
        "residual_fraction": gap_after / gap_before,
    }


def overall_gain_ceiling(failure_share, gain_points):
    """Toy selection effect: guidance was measured only on flagged
    failure cases. If flagged failures are a share f of all views and
    guidance changes nothing elsewhere, the overall gain is f * gain.
    The abstract does not state f."""
    return failure_share * gain_points


def gap_relative_readings(gap_points, unfamiliar_scores):
    """Toy: a point gap without absolute scores has no fixed meaning.

    For each hypothetical unfamiliar score, the familiar score and the
    relative advantage. The abstract gives the gap only.
    """
    return {
        u: {"familiar": u + gap_points, "relative": gap_points / u}
        for u in unfamiliar_scores
    }


def rounding_interval(value, decimals):
    """True-value interval [lo, hi) implied by printed precision."""
    half = Fraction(1, 2 * 10 ** decimals)
    return (value - half, value + half)


def failure_cases_per_model():
    """Lower bound on mean flagged cases per model if split evenly
    (the split itself is not stated)."""
    return Fraction(FAILURE_CASES_LOWER_BOUND, MODELS)
