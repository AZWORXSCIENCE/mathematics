# Theory: Linear Equations

A nondegenerate linear equation in one real variable x is a first-degree polynomial equality reducible to the canonical form ax + b = 0 with real constants a, b \in \mathbb{R} and a nonzero. We also classify the degenerate a = 0 case. More generally, a linear equation in n variables x_1, \dots, x_n takes the form \sum_{j=1}^n a_j x_j = c, where every unknown appears solely to the first power with no cross-products or transcendental operations. Any real assignment satisfying the equality is a solution, and the collection of all solutions forms the solution set. Historically, systematic algebraic balancing and row elimination evolved into coordinate geometry after René Descartes (1637) and modern matrix theory (A\mathbf{x} = \mathbf{b}), which unifies algebraic equation solving with geometric intersections and vector combinations.

Because (\mathbb{R}, +, \cdot) is a field, every one-variable linear equation ax + b = 0 falls into one of three mutually exclusive regimes: a unique solution S = \{-b/a\} when a \neq 0 (conditional equation), no solution S = \emptyset when a = 0 and b \neq 0 (contradiction), or infinitely many solutions S = \mathbb{R} when a = 0 and b = 0 (identity). For a 2×2 linear system a_{11}x + a_{12}y = b_1 and a_{21}x + a_{22}y = b_2, Gilbert Strang's row picture interprets each equation with a nonzero coefficient row as a straight line in \mathbb{R}^2, whereas the column picture seeks scalar weights (x, y) combining the column vectors into the right-hand side. The determinant D = a_{11}a_{22} - a_{12}a_{21} governs solvability: when D \neq 0, the two lines intersect at a unique point; when D = 0, the system is singular—either inconsistent or dependent. For nonzero coefficient rows, compare the augmented rank (or the Cramer numerators); a row 0 = c with nonzero c is always inconsistent. If all coefficients vanish, both right-hand sides must be zero for all points to solve the system. In pure mathematics, coefficients are dimensionless (unit: "1"). When linear equations model physical systems—such as uniform-motion rendezvous x_1 + v_1 t = x_2 + v_2 t—dimensional homogeneity requires every additive term to share identical physical dimensions (\dim(ax) = \dim(b)), fixing \dim(x) = \dim(b)/\dim(a).

Three worked examples progress from introductory manipulation to parametric system analysis. At the beginner level, solving 3x - 12 = 0 adds 12 to both sides (3x = 12) and divides by 3 \neq 0 to yield x = 4, verified by substitution 3(4) - 12 = 0. At the intermediate level, solving \frac{2x - 1}{3} + \frac{x + 4}{6} = \frac{5}{2} multiplies both sides by the nonzero least common denominator 6 to clear fractions, giving 2(2x - 1) + (x + 4) = 15 \implies 5x + 2 = 15 \implies x = 13/5 = 2.6, checked via 4.2/3 + 6.6/6 = 1.4 + 1.1 = 2.5. At the advanced introductory level, the 2×2 system 2x + 3y = 8 and 5x - y = 3 has determinant D = 2(-1) - 3(5) = -17 \neq 0, D_x = -17, and D_y = -34, yielding the unique intersection (x, y) = (1, 2); meanwhile, the parametric system kx + 2y = 4 and 3x + 6y = 12 has D = 6(k - 1), D_x = 0, and D_y = 12(k - 1), giving the unique solution (0, 2) for all k \neq 1 and infinitely many solutions \{(x, 2 - x/2) : x \in \mathbb{R}\} when k = 1.

A common misconception is to treat equality as an instruction to calculate, rather than as a symmetric relation. Kieran (1981) is a research-handoff reference for this topic; the full article remains pending direct verification. Learners also routinely divide silently by variable expressions (discarding x = 0 roots), overlook excluded denominator values in rational equations reducible to linear form, or misread D = 0 as always implying "no solution" without distinguishing parallel from coincident lines. Linear equations underpin financial break-even analysis, stoichiometric mass balance, DC circuit networks, calibration curves, and dimensional exponent solving, yet break down for nonlinear constraints and suffer numerical amplification in IEEE 754 float64 when nearly parallel lines yield a large condition number \kappa(A). As the Tier 0 root of Mission 05, math.algebra.linear-equations directly supports linear-functions, vectors-2d, right-triangles, derivative-intro, discrete-intro, and si-units.

## Learning objectives

- Classify one-variable linear equations ax + b = 0 into unique-solution, inconsistent (no solution), and identity (infinitely many solutions) cases.
- Apply equivalence-preserving algebraic transformations over the real numbers and verify candidate solutions by back-substitution.
- Solve 2x2 linear systems using elimination and Cramer's determinant criterion, interpreting solutions geometrically as line intersections.
- Identify numerical ill-conditioning in nearly parallel linear systems and apply bounded finite-input validation in Python.

## Assumptions and scope

- All coefficients and unknowns are finite real numbers. The executable example accepts binary64 inputs.
- For unique one-variable solvability, the leading coefficient satisfies a != 0.
- For unique 2x2 solvability, the coefficient determinant satisfies det(A) = a_11 a_22 - a_12 a_21 != 0.
- Finite binary64 coefficients are interpreted exactly as rational numbers for rank classification; unique solutions are rounded once to binary64. Output representability is checked.

## Key equations and symbols

$$
a x + b = 0 \implies x = -\frac{b}{a} \quad (a \neq 0)
$$

| Symbol | Meaning | Unit in abstract example |
| --- | --- | --- |
| `x` | unknown real scalar variable | 1 |
| `a` | linear coefficient | 1 |
| `b` | constant term | 1 |

$$
\begin{cases} a_{11} x + a_{12} y = b_1 \ a_{21} x + a_{22} y = b_2 \end{cases}, \quad D = a_{11}a_{22} - a_{12}a_{21}
$$

| Symbol | Meaning | Unit in abstract example |
| --- | --- | --- |
| `x` | first unknown real scalar | 1 |
| `y` | second unknown real scalar | 1 |
| `a_{ij}` | coefficient in row i, column j | 1 |
| `b_i` | right-hand-side constant in equation i | 1 |
| `D` | determinant of the 2x2 coefficient matrix | 1 |

## References and computational evidence

Research bibliography keys: `abramson2021algtrig`, `strang2023ila`, `mitocw1806sc`, `kieran1981equality`, `ieee754_2019`, `goldberg1991float`, `susanto2021matx`. Inspect [references.bib](references.bib) and the [source registry](../../SOURCE_REGISTRY.json) for locators, research-reported rights, and separate engineering check status. Candidate references are not verified merely by inclusion.

[Derivations](derivation.md) · [Indonesian learning notes](learn.id.md) · [Executable Python](examples.py) · [Test cases](test_cases.json) · [Evidence](evidence.md).
