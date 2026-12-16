# Theory: Two-Dimensional Vectors

A two-dimensional Euclidean vector is an element \mathbf{u} = (u_x, u_y) = u_x\hat{\mathbf{i}} + u_y\hat{\mathbf{j}} \in \mathbb{R}^2 encoding magnitude and, for nonzero vectors, direction, invariant under rigid translation of its initial point. Equipped with component-wise addition \mathbf{u} + \mathbf{v} = (u_x + v_x, u_y + v_y), scalar multiplication c\mathbf{u} = (cu_x, cu_y), and the Euclidean inner product \mathbf{u}\cdot\mathbf{v} = u_x v_x + u_y v_y, \mathbb{R}^2 forms a two-dimensional real inner-product space generalizing René Descartes's 1637 plane coordinate description.

Vector addition obeys commutativity, associativity, additive identity \mathbf{0} = (0, 0), and additive inverses -\mathbf{u}. The Euclidean norm \|\mathbf{u}\| = \sqrt{\mathbf{u}\cdot\mathbf{u}} = \sqrt{u_x^2 + u_y^2} satisfies positivity (\|\mathbf{u}\| \ge 0, equaling 0 iff \mathbf{u} = \mathbf{0}), homogeneity (\|c\mathbf{u}\| = |c|\|\mathbf{u}\|), the Cauchy–Schwarz inequality |\mathbf{u}\cdot\mathbf{v}| \le \|\mathbf{u}\|\|\mathbf{v}\|, and the triangle inequality \|\mathbf{u} + \mathbf{v}\| \le \|\mathbf{u}\| + \|\mathbf{v}\|. For any nonzero \mathbf{u}, the unit vector \hat{\mathbf{u}} = \mathbf{u}/\|\mathbf{u}\| preserves direction with norm 1. Two nonzero vectors are perpendicular iff \mathbf{u}\cdot\mathbf{v} = 0. The orthogonal projection of \mathbf{v} onto nonzero \mathbf{u} is \operatorname{proj}_{\mathbf{u}}\mathbf{v} = \frac{\mathbf{v}\cdot\mathbf{u}}{\|\mathbf{u}\|^2}\mathbf{u}, producing a unique orthogonal decomposition \mathbf{v} = \mathbf{v}_{\parallel} + \mathbf{v}_{\perp} with \mathbf{v}_{\perp} = \mathbf{v} - \operatorname{proj}_{\mathbf{u}}\mathbf{v} and \mathbf{v}_{\parallel}\cdot\mathbf{v}_{\perp} = 0. Dimensionally, every component of a physical vector shares identical units (m, m/s, N), unit vectors are dimensionless (unit: "1"), and the dot product multiplies the units of its operands (for example, work W = \mathbf{F}\cdot\Delta\mathbf{r} carries N·m = J).

Three worked examples build from algebraic components to orthogonal decomposition. At the beginner level, \mathbf{u} = (3, 4) and \mathbf{v} = (1, -2) yield \mathbf{u} + \mathbf{v} = (4, 2), \|\mathbf{u}\| = 5, and \hat{\mathbf{u}} = (0.6, 0.8). At the intermediate level, for \mathbf{u} = (3, 4) and \mathbf{w} = (1, 2), the dot product is \mathbf{u}\cdot\mathbf{w} = 11 and \|\mathbf{w}\| = \sqrt{5}, giving \cos\theta = \frac{11}{5\sqrt{5}} and \theta \approx 0.179853500 rad (10.304846°). At the advanced introductory level, projecting \mathbf{w} = (1, 2) onto \mathbf{u} = (3, 4) yields \operatorname{proj}_{\mathbf{u}}\mathbf{w} = (33/25, 44/25) = (1.32, 1.76) and orthogonal residual \mathbf{w}_{\perp} = (-8/25, 6/25) = (-0.32, 0.24), verified to zero dot product exactly in rational arithmetic.

Randall Knight's (1995) Vector Knowledge Test of approximately 300 university engineering students found that only about one-third indicated familiarity with computing magnitudes or recognizing vector components even after high-school math/physics and a semester of college calculus. Frequent errors include adding magnitudes directly (\|\mathbf{u} + \mathbf{v}\| \neq \|\mathbf{u}\| + \|\mathbf{v}\| unless codirectional), assuming equal-magnitude vectors must be parallel or antiparallel, treating vectors as pinned to one origin, and computing math.sqrt(x*x + y*y) naively—which overflows IEEE 754 binary64 at 1e200 even though the true norm 1.414e200 is representable via math.hypot(x, y). 2D vectors drive navigation, robotics kinematics, graphics, force resolution (newtons-second-law), uniform 2D motion (uniform-motion), and mechanical work (energy-conservation), while excluding 3D cross products and curved manifolds. Depends on linear-equations; directly feeds uniform-motion, newtons-second-law, and energy-conservation.

## Learning objectives

- Represent 2D Euclidean vectors in Cartesian component form u = (u_x, u_y) and perform vector addition, subtraction, and scalar multiplication.
- Compute Euclidean norms safely without floating-point overflow, construct unit vectors, and verify the Cauchy-Schwarz and triangle inequalities.
- Evaluate the algebraic and geometric dot product to test orthogonality and compute angles between nonzero vectors.
- Decompose a vector into parallel and orthogonal components via vector projection.

## Assumptions and scope

- Vectors reside in the real 2D Euclidean inner-product space R^2 with standard orthonormal basis i = (1, 0) and j = (0, 1).
- All vector components are finite real numbers.
- Unit directions and projection axes must be nonzero; both vectors must be nonzero to define the angle.

## Key equations and symbols

$$
\mathbf{u} + \mathbf{v} = (u_x + v_x, u_y + v_y), \quad \|\mathbf{u}\| = \sqrt{u_x^2 + u_y^2}
$$

| Symbol | Meaning | Unit in abstract example |
| --- | --- | --- |
| `\mathbf{u}` | first 2D vector (u_x, u_y) | 1 |
| `\mathbf{v}` | second 2D vector (v_x, v_y) | 1 |
| `\\|\mathbf{u}\\|` | Euclidean norm  (magnitude) of u | 1 |
| `u_x,u_y` | components of u | 1 |
| `v_x,v_y` | components of v | 1 |

$$
\mathbf{u} \cdot \mathbf{v} = u_x v_x + u_y v_y = \|\mathbf{u}\|\|\mathbf{v}\|\cos\theta, \quad \operatorname{proj}_{\mathbf{u}}\mathbf{v} = \frac{\mathbf{v}\cdot\mathbf{u}}{\|\mathbf{u}\|^2}\mathbf{u}
$$

| Symbol | Meaning | Unit in abstract example |
| --- | --- | --- |
| `\mathbf{u} \cdot \mathbf{v}` | Euclidean dot (scalar) product | 1 |
| `\theta` | angle between nonzero vectors in [0, pi] | rad |
| `\operatorname{proj}_{\mathbf{u}}\mathbf{v}` | orthogonal vector projection of v onto u | 1 |
| `u,v` | nonzero u and vector v; both nonzero for angle | 1 |
| `u_x,u_y,v_x,v_y` | Cartesian components | 1 |
| `\|\|u\|\|,\|\|v\|\|` | Euclidean vector magnitudes | 1 |

## References and computational evidence

Research bibliography keys: `strang2016calc3`, `axler2024ladr`, `strang2023ila`, `knight1995vectors`, `ieee754_2019`, `goldberg1991float`. Inspect [references.bib](references.bib) and the [source registry](../../SOURCE_REGISTRY.json) for locators, research-reported rights, and separate engineering check status. Candidate references are not verified merely by inclusion.

[Derivations](derivation.md) · [Indonesian learning notes](learn.id.md) · [Executable Python](examples.py) · [Test cases](test_cases.json) · [Evidence](evidence.md).
