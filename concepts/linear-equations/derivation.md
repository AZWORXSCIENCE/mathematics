# Derivations: Linear Equations

## Existence and uniqueness (one variable)

Let $a,b\in\mathbb R$ and $a\ne0$. If $ax+b=0$, adding the additive inverse of $b$ to both sides gives $ax=-b$. Multiplying both sides by the reciprocal of $a$ yields

$$x=-\frac ba.$$

Conversely, $a(-b/a)+b=0$, so this value exists and is unique. If $a=0$, the equation reduces to $b=0$: every real number solves it when $b=0$, and none solves it otherwise.

## Elimination and Cramer's formula (two variables)

For

$$
\begin{aligned}
a_{11}x+a_{12}y&=b_1,\\
a_{21}x+a_{22}y&=b_2,
\end{aligned}
$$

define $D=a_{11}a_{22}-a_{12}a_{21}$. Multiply the first equation by $a_{22}$ and the second by $a_{12}$ and subtract to eliminate $y$. Likewise multiply the second by $a_{11}$ and the first by $a_{21}$ and subtract to eliminate $x$.

$$
Dx=b_1a_{22}-a_{12}b_2,\qquad Dy=a_{11}b_2-b_1a_{21}.
$$

When $D\ne0$, divide both expressions by $D$ to obtain the unique solution. Substitution into the first equation gives

$$
a_{11}x+a_{12}y=\frac{b_1(a_{11}a_{22}-a_{12}a_{21})}{D}=b_1,
$$

and the calculation for the second yields $b_2$. This proves existence as well as uniqueness.

When $D=0$ and at least one coefficient is nonzero, the coefficient matrix has rank one. If either eliminated numerator is nonzero, the system is inconsistent. Otherwise its augmented matrix has rank one too, and infinitely many points solve it. When the coefficient matrix is zero, the right-hand sides must both be zero to avoid contradiction.

The example code uses exact rational representations of the binary64 inputs to classify rank rather than confusing a small determinant with zero. This corrects the draft's tolerance-dependent classification; it does not remove sensitivity to measurement error.
