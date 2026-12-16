# Derivations: Linear Functions

## Characterizing a constant rate of change

A function $f:\mathbb R\to\mathbb R$ has fixed difference quotient $m$ for every pair of distinct arguments if and only if $f(x)=mx+b$ for a constant $b$.

If $f(x)=mx+b$, then

$$
\frac{f(x_2)-f(x_1)}{x_2-x_1}
=\frac{(mx_2+b)-(mx_1+b)}{x_2-x_1}=m,
\qquad x_1\ne x_2.
$$

Conversely, fix $x_1=0$ and let $b=f(0)$. For $x\ne0$, the fixed difference quotient gives $(f(x)-b)/x=m$, hence $f(x)=mx+b$. At $x=0$ the equation holds by definition.

## Additivity and strict linearity

For an affine function, requiring $f(u+v)=f(u)+f(v)$ for all real $u,v$ gives

$$m(u+v)+b=mu+mv+2b\quad\Longleftrightarrow\quad b=0.$$

When $b=0$, both additivity and homogeneity $f(cu)=cf(u)$ hold. Thus the map is linear in the vector-space sense exactly when its intercept is zero.
