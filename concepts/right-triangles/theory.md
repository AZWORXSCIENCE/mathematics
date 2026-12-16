# Theory: Trigonometry

Right-triangle trigonometry defines six scale-invariant ratios of side lengths—sine (\sin\theta = \text{opp}/\text{hyp}), cosine (\cos\theta = \text{adj}/\text{hyp}), tangent (\tan\theta = \text{opp}/\text{adj}), and their reciprocals cosecant, secant, and cotangent—which depend strictly on the acute angle \theta \in (0, \pi/2) by Euclidean triangle similarity. Extending these ratios to the unit circle x^2 + y^2 = 1 defines (\cos\theta, \sin\theta) as the coordinates reached by traversing directed arc length \theta \in \mathbb{R}, elevating trigonometric ratios into periodic functions of real angles. Sine and cosine are defined everywhere; tangent and secant are undefined when cosine is zero, and cotangent and cosecant when sine is zero. Tangent and cotangent have period π. Historically, trigonometric tables developed from astronomical chord geometry and right-triangle surveying into modern analytic periodic functions foundational to physics and engineering.

Under the BIPM SI Brochure 9th edition (v3.01/v4.01, Table 4), the radian (rad = m/m = 1) is the coherent SI unit for plane angle, defined as arc length divided by radius (\theta = s/r). All six trigonometric functions are dimensionless (unit: "1"), and degree conversion follows \theta_{\text{rad}} = \theta_{\text{deg}} \cdot \pi/180. Core relations include the Pythagorean identities (\sin^2\theta + \cos^2\theta = 1, 1 + \tan^2\theta = \sec^2\theta), cofunction identities (\sin(\frac{\pi}{2} - \theta) = \cos\theta), parity (\sin(-\theta) = -\sin\theta, \cos(-\theta) = \cos\theta), and exact special-angle values at 0, \pi/6, \pi/4, \pi/3, \pi/2. For arbitrary Euclidean triangles, the Law of Cosines c^2 = a^2 + b^2 - 2ab\cos\gamma generalizes Pythagoras's theorem, and the Law of Sines a/\sin\alpha = b/\sin\beta = c/\sin\gamma determines remaining sides and angles—with explicit care required in the SSA (side-side-angle) ambiguous case, where acute \alpha and b\sin\alpha < a < b admit two non-congruent triangles (\beta_1 acute and \beta_2 = \pi - \beta_1 obtuse).

Three worked examples progress from basic right triangles to oblique SSA diagnostics. At the beginner level, a 3–4–5 right triangle (opp = 3, adj = 4, hyp = 5) gives \sin\theta = 0.6, \cos\theta = 0.8, \tan\theta = 0.75, and \theta = \arctan(3/4) \approx 0.643501109 rad (36.869898°). At the intermediate level, measuring a building's top at an elevation angle of 30° (\pi/6 rad) from horizontal distance 50 m gives height above the observer’s horizontal line h = 50\tan(\pi/6) = 50/\sqrt{3} \approx 28.867513459 m. At the advanced introductory level, an oblique triangle with a = 7, b = 10, and included angle \gamma = 60° yields c = \sqrt{49 + 100 - 70} = \sqrt{79} \approx 8.888194417, \alpha \approx 43.003912°, and \beta \approx 76.996088° (\alpha + \beta + 60° = 180°); by contrast, SSA data a = 7, b = 10, \alpha = 30° satisfies b\sin 30° = 5 < 7 < 10, yielding \sin\beta = 5/7 and two valid triangles with \beta_1 \approx 45.584691° and \beta_2 \approx 134.415309°.

Learners may struggle to transition from right-triangle ratios to the sine and cosine functions on the unit circle (Weber, 2005; the publisher metadata was inspected, but a complete claim review is pending). Other frequent errors include degree/radian mismatches in software, assuming \sin(\alpha + \beta) = \sin\alpha + \sin\beta, and missing obtuse roots when using \arcsin (whose principal range is [-\pi/2, \pi/2]). Euclidean trigonometry supports surveying, optics, wave physics, inclined-plane force resolution (newtons-second-law), projectile decomposition (constant-acceleration), trigonometric derivatives (derivative-intro), and pendulum torque (simple-pendulum), while spherical surfaces require spherical trigonometry. Depends on linear-equations and linear-functions.

## Learning objectives

- Define the six trigonometric ratios (sin, cos, tan, csc, sec, cot) on right triangles and extend them cleanly to arbitrary real angles on the unit circle.
- Derive and verify exact trigonometric values for special angles (0, pi/6, pi/4, pi/3, pi/2) and prove the Pythagorean identity sin^2(theta) + cos^2(theta) = 1.
- Convert fluently between radians (SI coherent unit 1) and degrees, and apply cofunction and periodicity identities.
- Solve oblique triangles using the Law of Cosines and Law of Sines, including diagnosing the SSA ambiguous case.

## Assumptions and scope

- Triangles reside in flat Euclidean geometry where interior angles sum to pi rad (180 degrees).
- Right-triangle side lengths are strictly positive finite reals; acute angles satisfy 0 < theta < pi/2 rad.
- All computational trigonometric functions accept angles in radians unless explicitly converted from degrees.

## Key equations and symbols

$$
\sin\theta = \frac{\text{opp}}{\text{hyp}}, \quad \cos\theta = \frac{\text{adj}}{\text{hyp}}, \quad \tan\theta = \frac{\sin\theta}{\cos\theta} \; (\cos\theta \neq 0)
$$

| Symbol | Meaning | Unit in abstract example |
| --- | --- | --- |
| `\theta` | plane angle measured in radians | rad |
| `\text{opp}` | side length opposite angle theta | 1 |
| `\text{adj}` | side length adjacent to angle theta | 1 |
| `\text{hyp}` | hypotenuse length opposite the right angle | 1 |

$$
\sin^2\theta + \cos^2\theta = 1, \quad c^2 = a^2 + b^2 - 2ab\cos\gamma, \quad \frac{a}{\sin\alpha} = \frac{b}{\sin\beta} = \frac{c}{\sin\gamma}
$$

| Symbol | Meaning | Unit in abstract example |
| --- | --- | --- |
| `a, b, c` | side lengths of a Euclidean triangle | 1 |
| `\alpha, \beta, \gamma` | interior angles opposite sides a, b, c | rad |
| `\theta` | angle for unit-circle identity | rad |

## References and computational evidence

Research bibliography keys: `abramson2021algtrig`, `bipm2026sibrochure`, `weber2005trig`, `ieee754_2019`, `goldberg1991float`, `susanto2021matx`. Inspect [references.bib](references.bib) and the [source registry](../../SOURCE_REGISTRY.json) for locators, research-reported rights, and separate engineering check status. Candidate references are not verified merely by inclusion.

[Derivations](derivation.md) · [Indonesian learning notes](learn.id.md) · [Executable Python](examples.py) · [Test cases](test_cases.json) · [Evidence](evidence.md).
