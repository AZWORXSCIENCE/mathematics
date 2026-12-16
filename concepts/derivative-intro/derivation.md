# Derivations: Introduction to Derivatives

## Differentiability implies continuity

If $f'(a)$ exists and is finite, then for $x\ne a$,

$$f(x)-f(a)=\frac{f(x)-f(a)}{x-a}(x-a).$$

The limits of the factors are $f'(a)$ and zero, so the limit of the difference is zero. Thus $\lim_{x\to a}f(x)=f(a)$.

## Product rule

Assume $f$ and $g$ are differentiable at $x$, so $g$ is continuous there. Add and subtract the same cross term in the difference quotient:

$$
\frac{f(x+h)g(x+h)-f(x)g(x)}{h}
=\frac{f(x+h)-f(x)}h g(x+h)
+f(x)\frac{g(x+h)-g(x)}h.
$$

Taking $h\to0$ gives $(fg)'(x)=f'(x)g(x)+f(x)g'(x)$.

## Central-difference error

For $f\in C^3$ locally, Taylor expansion with Peano remainder gives

$$
f(x\pm h)=f(x)\pm hf'(x)+\frac{h^2}{2}f''(x)
\pm\frac{h^3}{6}f'''(x)+o(h^3).
$$

Subtract, then divide by $2h$:

$$
\frac{f(x+h)-f(x-h)}{2h}-f'(x)
=\frac{h^2}{6}f'''(x)+o(h^2).
$$

If $f\in C^5$ locally, the final remainder is instead $O(h^4)$. The leading truncation error therefore scales like $h^2$; in floating-point arithmetic, subtracting nearby samples can introduce error proportional to $\varepsilon |f|/h$. Balancing these terms gives a scale-dependent step size of order $\varepsilon^{1/3}$ for unit-scale well-behaved functions. No single optimal step works for every function or numeric scale. The estimate assumes symmetric real spacing; the code divides by the actual separation of distinct representable sample points.
