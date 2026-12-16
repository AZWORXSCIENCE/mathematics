# Derivations: Trigonometry

## Pythagorean identity

A point on the unit circle has coordinates $(x,y)=(\cos\theta,\sin\theta)$ and satisfies $x^2+y^2=1$. Consequently

$$\cos^2\theta+\sin^2\theta=1.$$

For acute right triangles the same identity follows from dividing Pythagoras's equation by the square of the positive hypotenuse.

## Law of cosines

Place vertex $C$ at the origin, vertex $A$ at $(b,0)$ and vertex $B$ at $(a\cos\gamma,a\sin\gamma)$. The distance from $A$ to $B$ is $c$:

$$
\begin{aligned}
c^2&=(a\cos\gamma-b)^2+(a\sin\gamma)^2\\
&=a^2(\cos^2\gamma+\sin^2\gamma)-2ab\cos\gamma+b^2\\
&=a^2+b^2-2ab\cos\gamma.
\end{aligned}
$$

The equivalent form

$$c^2=(a-b)^2+4ab\sin^2(\gamma/2)$$

follows from $1-\cos\gamma=2\sin^2(\gamma/2)$. This avoids subtracting nearly equal large squared lengths and is the form used by the scaled executable example.
