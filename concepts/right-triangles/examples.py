"""Euclidean triangle ratios and a stable law-of-cosines calculation."""
from __future__ import annotations

import math


def trig_ratios_right_triangle(opposite: float, adjacent: float) -> dict[str, float]:
    """Compute hypotenuse, acute angle (radians), and primary ratios."""
    if not all(math.isfinite(v) and v > 0 for v in (opposite, adjacent)):
        raise ValueError("Lengths must be finite and strictly positive.")
    hyp = math.hypot(opposite, adjacent)
    tangent = opposite / adjacent
    if not all(math.isfinite(v) for v in (hyp, tangent)):
        raise ValueError("Result exceeds the binary64 range.")
    return {"hypotenuse": hyp, "theta_rad": math.atan2(opposite, adjacent),
            "sin": opposite / hyp, "cos": adjacent / hyp, "tan": tangent}


def law_of_cosines_side(a: float, b: float, gamma_rad: float) -> float:
    """Equivalent half-angle form avoids subtracting nearly equal squares."""
    if not all(math.isfinite(v) for v in (a, b, gamma_rad)):
        raise ValueError("Inputs must be finite real numbers.")
    if a <= 0 or b <= 0 or not (0 < gamma_rad < math.pi):
        raise ValueError("Require a > 0, b > 0, and 0 < gamma < pi.")
    scale = max(a, b)
    cross = 2 * math.sqrt(a / scale) * math.sqrt(b / scale) * math.sin(gamma_rad / 2)
    result = scale * math.hypot((a - b) / scale, cross)
    if not math.isfinite(result) or result == 0:
        raise ValueError("Side is outside the representable positive binary64 range.")
    return result
