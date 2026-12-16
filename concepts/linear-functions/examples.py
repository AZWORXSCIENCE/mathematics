"""Bounded binary64 affine function utilities."""
from __future__ import annotations

from fractions import Fraction
import math


def _finite(*values: float) -> None:
    if not all(math.isfinite(v) for v in values):
        raise ValueError("Inputs must be finite real numbers.")


def _float(value: Fraction) -> float:
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError("Result exceeds the binary64 range.") from exc
    if value and result == 0:
        raise ValueError("Nonzero result underflows binary64.")
    return result


def linear_from_two_points(
    x1: float, y1: float, x2: float, y2: float,
) -> tuple[float, float]:
    """Return slope and intercept; only identical x coordinates are vertical."""
    _finite(x1, y1, x2, y2)
    a, b, c, d = map(lambda v: Fraction.from_float(float(v)), (x1, y1, x2, y2))
    if c == a:
        raise ValueError("Equal x coordinates do not define a unique affine function.")
    m = (d - b) / (c - a)
    return _float(m), _float(b - m * a)


def eval_linear(m: float, b: float, x: float) -> float:
    """Evaluate f(x)=mx+b; reject overflow rather than returning infinity."""
    _finite(m, b, x)
    a, c, v = map(lambda n: Fraction.from_float(float(n)), (m, b, x))
    return _float(a * v + c)


def is_strictly_linear(m: float, b: float) -> bool:
    """Check the exact linear-map condition b=0."""
    _finite(m, b)
    return b == 0.0
