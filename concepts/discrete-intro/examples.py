"""Finite discrete probability examples; no sampling or external services."""
from __future__ import annotations

from fractions import Fraction
import math
from typing import Sequence


def _probability(value: float) -> None:
    if not math.isfinite(value) or not 0 <= value <= 1:
        raise ValueError("Probability must be finite and in [0,1].")


def validate_pmf(probs: Sequence[float], tol: float = 1e-12) -> bool:
    """Require each probability in [0,1]; tolerance applies to the sum only."""
    if not 1 <= len(probs) <= 100_000:
        raise ValueError("Sample space must have 1 to 100000 entries.")
    if not math.isfinite(tol) or not 0 <= tol <= 1e-6:
        raise ValueError("Tolerance must be in [0,1e-6].")
    for p in probs:
        _probability(p)
    total = math.fsum(probs)
    if abs(total - 1) > tol:
        raise ValueError("Probabilities must sum to 1.")
    return True


def bayes_posterior(prior: float, likelihood: float, false_positive: float) -> float:
    """Binary Bayes with exact arithmetic on input probabilities."""
    for v in (prior, likelihood, false_positive):
        _probability(v)
    p, t, f = map(lambda v: Fraction.from_float(float(v)), (prior, likelihood, false_positive))
    numerator = t * p
    evidence = numerator + f * (1 - p)
    if evidence == 0:
        raise ValueError("Conditioning event has zero probability.")
    return float(numerator / evidence)


def binomial_pmf(n: int, k: int, p: float) -> float:
    """PMF computed with bounded n <= 1000; final conversion may underflow."""
    if type(n) is not int or type(k) is not int or not 0 <= k <= n <= 1000:
        raise ValueError("Require integers 0 <= k <= n <= 1000.")
    _probability(p)
    q = Fraction.from_float(float(p))
    return float(math.comb(n, k) * q**k * (1 - q)**(n-k))
