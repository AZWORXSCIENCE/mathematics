# Theory: Linear Functions

In introductory algebra and calculus, a linear function is a mapping f: \mathbb{R} \to \mathbb{R} defined by f(x) = mx + b with constants m, b \in \mathbb{R}, whose Cartesian graph is a non-vertical straight line having constant rate of change (slope) m and vertical intercept (0, b). Crucially, in formal linear algebra, f(x) = mx + b is strictly an affine function unless b = 0; only T(x) = mx obeys the vector-space linearity axioms T(u + v) = T(u) + T(v) and T(cu) = cT(u) for all u, v, c \in \mathbb{R}. Making this terminological distinction explicit early prevents conceptual confusion when advancing to linear operators. Historically, coordinate lines descend from René Descartes's plane coordinates (1637), unified with modern functional notation f(x) linking tabular, graphical, and symbolic representations.

Every non-vertical line can be expressed equivalently in slope-intercept form y = mx + b, point-slope form y - y_1 = m(x - x_1), or standard form Ax + By = C (B \neq 0). Linear functions partition into three qualitative behaviors: strictly increasing (m > 0), strictly decreasing (m < 0), and constant (m = 0, horizontal line f(x) = b). Vertical lines x = c fail the function uniqueness criterion and have undefined slope (\Delta x = 0). Distinct non-vertical lines are parallel iff m_1 = m_2 and b_1 \neq b_2, and perpendicular iff m_1 m_2 = -1 (m_1, m_2 \neq 0). Every non-constant linear function (m \neq 0) is a bijection on \mathbb{R} with linear inverse f^{-1}(y) = (y - b)/m, and composition (f \circ g)(x) = m_1(m_2 x + b_2) + b_1 = (m_1 m_2)x + (m_1 b_2 + b_1) preserves the affine form; strict linearity requires the composite intercept to be zero. Dimensionally, when x carries unit [X] and f(x) carries unit [Y], the intercept b has unit [Y] while the slope m = \Delta y / \Delta x carries compound unit [Y]/[X] (such as m/s in uniform motion x(t) = vt + x_0).

Worked examples span beginner evaluation through applied modeling. At the beginner level, f(x) = 3x - 1 evaluates to f(0) = -1, f(4) = 11, and f(10) = 29, with x-intercept 3x - 1 = 0 \implies x = 1/3. At the intermediate level, the line through (2, 5) and (6, 17) has slope m = (17 - 5)/(6 - 2) = 3 and intercept b = 5 - 3(2) = -1, yielding f(x) = 3x - 1; the perpendicular line through (6, 17) has m_\perp = -1/3 and b_\perp = 17 - (-1/3)(6) = 19, giving g(x) = -\frac{1}{3}x + 19. At the advanced introductory level, a sensor lab with fixed cost 2,500 and marginal cost 15 per unit (C(q) = 2500 + 15q) and revenue R(q) = 40q reaches break-even at 25q = 2500 \implies q = 100 units where R(100) = C(100) = 4000; additionally, composing f(x) = 2x + 3 and g(x) = -4x + 5 gives (f \circ g)(x) = -8x + 13 versus (g \circ f)(x) = -8x - 7, demonstrating non-commutativity.

Common misconceptions to watch for (see the research-handoff bibliography, including Leinhardt, Zaslavsky, and Stein, 1990): overgeneralizing proportionality by assuming f(2x) = 2f(x) even when b \neq 0, confusing slope \Delta y / \Delta x with coordinate height y, and conflating zero slope (horizontal y = c) with undefined slope (vertical x = c). Linear functions directly underpin uniform motion (uniform-motion), Ohm's law, affine temperature conversions, and local tangent linearization (derivative-intro), though real phenomena depart from linearity whenever saturation, curvature, or quadratic drag appears. Depends on linear-equations; directly feeds right-triangles, derivative-intro, and uniform-motion.

## Learning objectives

- Define a real linear (affine) function f(x) = m x + b and interpret slope m as constant rate of change and b as y-intercept.
- Distinguish school-algebra affine functions (b != 0) from strict linear maps (b = 0) satisfying additivity and homogeneity.
- Construct linear functions from two points or point-slope data, and identify horizontal, vertical (non-function), parallel, and perpendicular lines.
- Analyze linear compositions, inverses (for m != 0), and quantitative break-even models.

## Assumptions and scope

- Domain and codomain are the real numbers R unless restricted by a modeling context.
- Parameters m and b are finite real constants.
- Invertibility requires nonzero slope m != 0; vertical lines x = c are relations rather than functions of x.
- Equal x values do not determine a unique affine function; exact b = 0 is required for strict linearity. Computational inputs are interpreted as binary64.

## Key equations and symbols

$$
f(x) = m x + b, \quad m = \frac{f(x_2) - f(x_1)}{x_2 - x_1} \; (x_2 \neq x_1)
$$

| Symbol | Meaning | Unit in abstract example |
| --- | --- | --- |
| `x` | independent real variable | 1 |
| `f(x)` | dependent function value | 1 |
| `m` | constant slope (rate of change) | 1 |
| `b` | y-intercept f(0) | 1 |
| `x_1,x_2` | distinct input coordinates | 1 |

$$
f^{-1}(y) = \frac{y - b}{m} \; (m \neq 0), \quad m_1 m_2 = -1 \; (\text{perpendicular non-vertical lines})
$$

| Symbol | Meaning | Unit in abstract example |
| --- | --- | --- |
| `f^{-1}` | inverse linear function | 1 |
| `y` | output value mapped back to input | 1 |
| `m_1` | slope of first non-vertical line | 1 |
| `m_2` | slope of perpendicular line | 1 |
| `m` | nonzero affine slope | 1 |
| `b` | vertical intercept | 1 |

## References and computational evidence

Research bibliography keys: `abramson2021algtrig`, `axler2024ladr`, `leinhardt1990functions`, `ieee754_2019`, `goldberg1991float`. Inspect [references.bib](references.bib) and the [source registry](../../SOURCE_REGISTRY.json) for locators, research-reported rights, and separate engineering check status. Candidate references are not verified merely by inclusion.

[Derivations](derivation.md) · [Indonesian learning notes](learn.id.md) · [Executable Python](examples.py) · [Test cases](test_cases.json) · [Evidence](evidence.md).
