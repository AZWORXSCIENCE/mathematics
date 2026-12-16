# Derivations: Discrete Probability

## Inclusion–exclusion

Partition $A\cup B$ into disjoint sets $A$ and $B\setminus A$. Likewise $B$ is the disjoint union of $A\cap B$ and $B\setminus A$. Finite additivity gives

$$
\begin{aligned}
P(A\cup B)&=P(A)+P(B\setminus A),\\
P(B)&=P(A\cap B)+P(B\setminus A).
\end{aligned}
$$

Substitution yields $P(A\cup B)=P(A)+P(B)-P(A\cap B)$.

## Bayes' theorem

Suppose $0<P(A)<1$ and $P(B)>0$. From the definition of conditional probability,

$$P(A\cap B)=P(A\mid B)P(B)=P(B\mid A)P(A).$$

Dividing by $P(B)$ gives Bayes' theorem. From the disjoint partition of $B$ by $A$ and its complement $A^c$,

$$
P(B)=P(B\mid A)P(A)+P(B\mid A^c)P(A^c).
$$

Substituting this denominator gives the displayed binary partition formula in the theory. In code, explicitly supplied conditional likelihood parameters allow endpoint priors as a model convention, provided the resulting evidence probability is nonzero.
