"""Finite-difference estimates for smooth functions and corner diagnostics."""
from __future__ import annotations

import math
from typing import Callable


def _grid(x: float, h: float) -> tuple[float, float]:
    if not math.isfinite(x) or not math.isfinite(h) or h <= 0:
        raise ValueError("Require finite x and h > 0.")
    left, right = x - h, x + h
    if not (math.isfinite(left) and math.isfinite(right) and left < x < right):
        raise ValueError("Step must give distinct finite sample points.")
    return left, right


def _slope(f: Callable[[float], float], a: float, b: float) -> float:
    ya, yb = f(a), f(b)
    if not all(math.isfinite(v) for v in (ya, yb, b - a)):
        raise ValueError("Non-finite function sample or interval.")
    result = (yb - ya) / (b - a)
    if not math.isfinite(result):
        raise ValueError("Non-finite difference quotient.")
    return result


def forward_diff(f: Callable[[float], float], x: float, h: float = 1e-7) -> float:
    """First-order forward difference, using actual representable spacing."""
    _, right = _grid(x, h)
    return _slope(f, x, right)


def central_diff(f: Callable[[float], float], x: float, h: float = 1e-5) -> float:
    """Second-order central difference for smooth f and symmetric spacing.

    Rounded sample points can be slightly asymmetric; use their actual
    separation. The estimate is not proof that a derivative exists.
    """
    left, right = _grid(x, h)
    return _slope(f, left, right)


def check_one_sided_agreement(
    f: Callable[[float], float], x: float, h: float = 1e-6, tol: float = 1e-3
) -> dict[str, float | bool]:
    """Diagnostic only: finite one-sided differences do not prove smoothness."""
    if not math.isfinite(tol) or tol < 0:
        raise ValueError("Tolerance must be finite and nonnegative.")
    a, b = _grid(x, h)
    left, right = _slope(f, a, x), _slope(f, x, b)
    return {"left": left, "right": right, "smooth_consistent": abs(left - right) <= tol}
