"""Two-dimensional vector operations with scaled angle and projection."""
from __future__ import annotations

import math

Vec2 = tuple[float, float]


def _check_vec(v: Vec2) -> None:
    if len(v) != 2 or not all(math.isfinite(x) for x in v):
        raise ValueError("Vector must contain two finite real numbers.")


def _finite_result(*values: float) -> None:
    if not all(math.isfinite(v) for v in values):
        raise ValueError("Result outside finite binary64 range.")


def vec_add(u: Vec2, v: Vec2) -> Vec2:
    _check_vec(u)
    _check_vec(v)
    result = (u[0] + v[0], u[1] + v[1])
    _finite_result(*result)
    return result


def vec_dot(u: Vec2, v: Vec2) -> float:
    _check_vec(u)
    _check_vec(v)
    result = u[0] * v[0] + u[1] * v[1]
    _finite_result(result)
    return result


def vec_norm(u: Vec2) -> float:
    """Avoid premature overflow from squaring components."""
    _check_vec(u)
    result = math.hypot(*u)
    _finite_result(result)
    return result


def _scaled(v: Vec2) -> Vec2:
    _check_vec(v)
    scale = max(abs(v[0]), abs(v[1]))
    if not scale:
        raise ValueError("Direction is undefined for the zero vector.")
    return v[0] / scale, v[1] / scale


def vec_angle(u: Vec2, v: Vec2) -> float:
    """Angle in radians [0,pi]; atan2 retains resolution near parallel."""
    ux, uy = _scaled(u)
    vx, vy = _scaled(v)
    return math.atan2(abs(ux * vy - uy * vx), ux * vx + uy * vy)


def vec_proj(v: Vec2, u: Vec2) -> Vec2:
    """Orthogonal projection of v onto a nonzero u."""
    _check_vec(v)
    ux, uy = _scaled(u)
    norm_sq = ux * ux + uy * uy
    scale = max(abs(v[0]), abs(v[1]))
    if not scale:
        return 0.0, 0.0
    comp = ((v[0] / scale) * ux + (v[1] / scale) * uy) / norm_sq
    result = ((comp * ux) * scale, (comp * uy) * scale)
    _finite_result(*result)
    return result
