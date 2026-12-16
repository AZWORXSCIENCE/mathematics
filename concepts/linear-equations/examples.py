"""Finite binary64 scalar equations and exact-rank 2x2 examples."""
from __future__ import annotations

from fractions import Fraction
import math
from typing import Any


def _fraction(value: float) -> Fraction:
    """Represent the supplied finite binary64 number exactly."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("Expected a finite real number.")
    try:
        number = float(value)
    except OverflowError as exc:
        raise ValueError("Input is outside the binary64 range.") from exc
    if not math.isfinite(number):
        raise ValueError("Expected a finite real number.")
    return Fraction.from_float(number)


def _result(value: Fraction) -> float:
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError("Solution is outside the binary64 range.") from exc
    if value and result == 0.0:
        raise ValueError("Nonzero solution underflows binary64.")
    return result


def solve_linear_1d(a: float, b: float) -> dict[str, Any]:
    """Solve a*x+b=0, distinguishing exact zero from small nonzero inputs."""
    a, b = _fraction(a), _fraction(b)
    if a == 0:
        status = "infinitely_many_solutions" if b == 0 else "no_solution"
        return {"status": status, "x": None}
    return {"status": "unique_solution", "x": _result(-b / a)}


def solve_linear_2x2(
    a11: float, a12: float, b1: float,
    a21: float, a22: float, b2: float,
) -> dict[str, Any]:
    """Classify exact rank of binary64 inputs; round unique solutions once.

    The determinant is a diagnostic float, or None when a nonzero
    determinant cannot be represented in binary64. It is never used
    after rounding to decide the solution class.
    """
    a, b, c, d, e, f = map(_fraction, (a11, a12, b1, a21, a22, b2))
    det = a * e - b * d
    dx, dy = c * e - b * f, a * f - c * d
    try:
        diagnostic = _result(det)
    except ValueError:
        diagnostic = None
    if det == 0:
        zero_matrix = not any((a, b, d, e))
        inconsistent = (zero_matrix and bool(c or f)) or bool(dx or dy)
        return {"status": "inconsistent" if inconsistent else "dependent",
                "solution": None, "det": diagnostic}
    return {"status": "unique", "solution": (_result(dx / det), _result(dy / det)),
            "det": diagnostic}
