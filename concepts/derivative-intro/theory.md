# Theory: Introduction to Derivatives

Let f: I \to \mathbb{R} be defined on an open interval I containing a. The derivative of f at a is the finite two-sided limit f'(a) = \lim_{h \to 0} \frac{f(a+h) - f(a)}{h}, equivalently \lim_{x \to a} \frac{f(x) - f(a)}{x - a}. Geometrically, f'(a) is the slope of the tangent linear approximation L(x) = f(a) + f'(a)(x - a); physically, it represents the instantaneous rate of change of f with respect to x. Judith Grabiner (1983) documents how the derivative concept evolved historically from Fermat's early tangent methods through Newton, Leibniz, Lagrange, Cauchy, and Weierstrass's formal limit rigorization.

Differentiability at a implies continuity at a, whereas continuity alone does not guarantee differentiability: f(x) = |x| is continuous at 0, yet its left derivative (-1) and right derivative (+1) disagree, so f'(0) fails to exist. Core differentiation rules—constant rule (c' = 0), linearity ((af + bg)' = af' + bg'), power rule ((x^n)' = nx^{n-1}), product rule ((fg)' = f'g + fg'), quotient rule ((f/g)' = (f'g - fg')/g^2 for g \neq 0), and chain rule ((f \circ g)'(x) = f'(g(x))g'(x))—together with (\sin x)' = \cos x, (\cos x)' = -\sin x, and (e^x)' = e^x support symbolic calculus. Dimensionally, dy/dx carries compound unit [Y]/[X] (for example, dx/dt has m/s, dv/dt has m/s², and dU/dx has J/m = N).

Three worked examples cover first principles, quotient differentiation, and optimization. At the beginner level, differentiating f(x) = x^2 at x = 3 from the definition gives \frac{(3+h)^2 - 9}{h} = 6 + h \to 6, with tangent line y = 6x - 9. At the intermediate level, f(x) = \frac{x^2 + 1}{x - 1} (x \neq 1) differentiates via the quotient rule to f'(x) = \frac{x^2 - 2x - 1}{(x-1)^2}, evaluating to f'(3) = 1/2 = 0.5. At the advanced introductory level, applying the product and chain rules to f(x) = x e^{-x^2/2} yields f'(x) = (1 - x^2)e^{-x^2/2}; critical points occur at x = \pm 1, and sign change from positive to negative identifies the global maximum f(1) = e^{-1/2} \approx 0.606530660.

Anthony Orton's (1983) clinical interviews demonstrated that students often execute symbolic rules procedurally while confusing instantaneous rate with average rate or function value. Additional misconceptions include assuming (fg)' = f'g', believing smaller step size h always improves numerical differentiation—in IEEE 754 float64, shrinking h too far can degrade central-difference accuracy because subtractive cancellation can grow as O(\varepsilon_{\text{mach}}/h) (rising from 1.114 × 10⁻¹¹ at h = 10^{-5} to 3.707 × 10⁻³ at h = 10^{-14} for \sin x at x = 1 using the nominal 2h denominator; this is an illustrative calculation, not a universal threshold)—and applying central differences blindly at symmetric corners like |x| at 0, where (|h| - |-h|)/(2h) = 0 conceals non-differentiability. Derivatives drive kinematics, Newtonian dynamics, conservative forces (F_x = -dU/dx), optimization, and differential equations. Depends on linear-equations, linear-functions, and right-triangles; unlocks constant-acceleration, energy-conservation, and simple-pendulum.

## Learning objectives

- Define the derivative f'(x) as the two-sided limit of the Newton difference quotient and interpret it geometrically as tangent-line slope and physically as instantaneous rate of change.
- Prove that differentiability implies continuity and demonstrate non-differentiability at corners, cusps, discontinuities, and vertical tangents.
- Derive and apply the linearity, power, product, quotient, and chain differentiation rules to algebraic and elementary transcendental functions.
- Quantify the trade-off between Taylor truncation error and IEEE 754 subtractive cancellation when approximating derivatives with finite differences.

## Assumptions and scope

- Function f is real-valued and defined on an open neighborhood containing the evaluation point x.
- The derivative f'(x) exists if and only if the two-sided limit of  (f(x+h) - f(x))/h as h -> 0 exists and is finite.
- Central difference has O(h^2) error for sufficiently smooth f (C^3 locally); a symmetric corner may appear to have zero slope. One-sided comparisons are diagnostics only.

## Key equations and symbols

$$
f'(x) = \frac{df}{dx} = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h}
$$

| Symbol | Meaning | Unit in abstract example |
| --- | --- | --- |
| `f'(x)` | first derivative of f evaluated at x | 1 |
| `h` | nonzero real increment approaching zero | 1 |
| `f` | real-valued function | 1 |
| `x` | evaluation coordinate | 1 |

$$
(fg)' = f'g + fg', \quad (f \circ g)'(x) = f'(g(x))\,g'(x), \quad f'(x) = \frac{f(x+h) - f(x-h)}{2h} + O(h^2)
$$

| Symbol | Meaning | Unit in abstract example |
| --- | --- | --- |
| `f, g` | differentiable real-valued functions | 1 |
| `O(h^2)` | second-order Taylor truncation error of central difference | 1 |
| `x` | evaluation coordinate | 1 |
| `h` | finite-difference step | 1 |
| `f' ,g'` | first derivatives of f and g | 1 |

## References and computational evidence

Research bibliography keys: `strang2016calc1`, `spivak2008calc`, `mitocw1801sc`, `grabiner1983derivative`, `orton1983diff`, `ieee754_2019`, `goldberg1991float`. Inspect [references.bib](references.bib) and the [source registry](../../SOURCE_REGISTRY.json) for locators, research-reported rights, and separate engineering check status. Candidate references are not verified merely by inclusion.

[Derivations](derivation.md) · [Indonesian learning notes](learn.id.md) · [Executable Python](examples.py) · [Test cases](test_cases.json) · [Evidence](evidence.md).
