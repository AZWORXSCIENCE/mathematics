# Derivations: Two-Dimensional Vectors

## Cauchy–Schwarz inequality

For $u=(u_x,u_y)$ and $v=(v_x,v_y)$, expand the product of squared Euclidean norms:

$$
\|u\|^2\|v\|^2-(u\cdot v)^2
=(u_xv_y-u_yv_x)^2\ge0.
$$

Taking nonnegative square roots, $|u\cdot v|\le\|u\|\|v\|$. Equality holds exactly when $u_xv_y=u_yv_x$.

## Triangle inequality

$$
\begin{aligned}
\|u+v\|^2&=\|u\|^2+2u\cdot v+\|v\|^2\\
&\le(\|u\|+\|v\|)^2.
\end{aligned}
$$

Taking square roots proves $\|u+v\|\le\|u\|+\|v\|$.

## Geometric interpretation of the dot product

For nonzero vectors forming angle $\theta$, the law of cosines gives

$$
\|u-v\|^2=\|u\|^2+\|v\|^2-2\|u\|\|v\|\cos\theta.
$$

Expanding the left side by inner-product bilinearity and equating terms gives $u\cdot v=\|u\|\|v\|\cos\theta$. The zero vector is excluded from the angle definition. The law-of-cosines derivation elsewhere in the library is Euclidean geometry, not an additional software dependency.
