# Theory: Probability

A finite discrete probability space consists of a non-empty finite sample space \Omega (the set of all elementary outcomes) and a dimensionless probability measure P: \mathcal{P}(\Omega) \to [0, 1] (unit: "1", invariant under physical unit rescaling of underlying observables) obeying Andrey Kolmogorov's (1933) three axioms: non-negativity (P(A) \ge 0), normalization (P(\Omega) = 1), and countable additivity (which reduces to finite additivity for this finite sample space: A \cap B = \emptyset \implies P(A \cup B) = P(A) + P(B)). Historically, probability developed from Pascal through Laplace, incorporating Thomas Bayes's 1763 Philosophical Transactions essay (communicated by Richard Price) on inverse conditional probability, before Kolmogorov's 1933 Grundbegriffe unified the discipline axiomatically. Both frequentist and Bayesian probability models typically use these axioms while interpreting probabilities differently.

Directly from Kolmogorov's axioms follow P(\emptyset) = 0, the complement rule P(A^c) = 1 - P(A), monotonicity (A \subseteq B \implies P(A) \le P(B)), and inclusion–exclusion P(A \cup B) = P(A) + P(B) - P(A \cap B). The naive counting ratio P(A) = |A|/|\Omega| is valid solely when all outcomes in finite \Omega are equally likely. Conditional probability P(A \mid B) = P(A \cap B)/P(B) (P(B) > 0) restricts the sample space to B. Two events are independent iff P(A \cap B) = P(A)P(B), whereas they are mutually exclusive iff P(A \cap B) = 0; two positive-probability events can never be both independent and mutually exclusive because P(A)P(B) > 0 \neq 0.

Combining conditional probability with a partition \{H_i\} of \Omega whose cells have positive probability yields the Law of Total Probability P(B) = \sum_i P(B \mid H_i)P(H_i) and Bayes' theorem P(H_k \mid B) = P(B \mid H_k)P(H_k)/P(B). For n independent Bernoulli(p) trials, the success count X follows the binomial PMF P(X = k) = \binom{n}{k} p^k (1 - p)^{n-k} with mean np and variance np(1 - p).

Three worked examples move from fair dice to Bayesian updating. At the beginner level, rolling two fair six-sided dice gives |\Omega| = 36 equally likely ordered pairs; six outcomes sum to 7 and six sum to ≥10, giving P(\text{sum} = 7) = P(\text{sum} \ge 10) = 6/36 = 1/6. At the intermediate level, drawing two balls from an urn containing 5 red and 3 blue balls yields P(R_1 \cap R_2) = (5/8)(4/7) = 5/14 \approx 0.357142857 without replacement (dependent) versus (5/8)^2 = 25/64 = 0.390625 with replacement (independent). At the advanced introductory level, consider a hypothetical binary screening model (synthetic values, not a real diagnostic test) with prevalence P(D) = 0.01, sensitivity P(+ \mid D) = 0.99, and false-positive rate P(+ \mid D^c) = 0.05; total positive rate is P(+) = (0.99)(0.01) + (0.05)(0.99) = 0.0594, yielding posterior P(D \mid +) = 0.0099/0.0594 = 1/6 \approx 0.166666667 (16.67%)—demonstrating why rare base rates yield substantial false-positive proportions even for highly sensitive tests.

Amos Tversky and Daniel Kahneman (1983) empirically documented the conjunction fallacy, in which intuitive representativeness judgments assign P(A \cap B) > P(A), violating set-inclusion monotonicity.

Learners also frequently equate independence with mutual exclusivity or transpose P(A \mid B) and P(B \mid A) (prosecutor's/base-rate fallacy). Discrete probability underpins reliability engineering, randomized algorithms, Bayesian diagnostics, statistical mechanics, and uncertainty quantification; continuous random variables and statistical inference are deferred to the future statistics repository. Depends on linear-equations.

## Learning objectives

- Formulate finite discrete probability spaces (Omega, P) satisfying Kolmogorov's axioms of non-negativity, normalization, and finite additivity.
- Distinguish naive equally-likely counting from general probability mass functions and apply complement and inclusion-exclusion rules.
- Compute conditional probabilities P(A | B), clearly separate statistical independence from mutual exclusivity, and contrast sampling with vs. without replacement.
- Apply the Law of Total Probability, Bayes' theorem, and the binomial distribution to exact inference problems while avoiding conjunction and base-rate fallacies.

## Assumptions and scope

- Sample space Omega is finite and non-empty (discrete probability scope).
- Every elementary outcome probability satisfies 0 <= P(omega) <= 1 and sum_{omega in Omega} P(omega) = 1.
- Conditional probability P(A | B) is defined strictly for conditioning events with P(B) > 0.
- Binomial trials are independent and identically distributed with constant success probability p in [0, 1].
- Displayed Bayes partition form uses 0 < P(A) < 1 and P(B) > 0 so both conditionals are defined; the code accepts explicitly specified likelihoods at prior endpoints.

## Key equations and symbols

$$
P(A \cup B) = P(A) + P(B) - P(A \cap B), \quad P(A \mid B) = \frac{P(A \cap B)}{P(B)} \; (P(B) > 0)
$$

| Symbol | Meaning | Unit in abstract example |
| --- | --- | --- |
| `P(A)` | probability of event A in [0, 1] | 1 |
| `P(A \mid B)` | conditional probability of A given event B | 1 |
| `A,B` | events in the finite sample space | 1 |
| `P` | probability measure | 1 |

$$
P(A \mid B) = \frac{P(B \mid A) P(A)}{P(B \mid A) P(A) + P(B \mid A^c) P(A^c)}, \quad P(X = k) = \binom{n}{k} p^k (1 - p)^{n-k}
$$

| Symbol | Meaning | Unit in abstract example |
| --- | --- | --- |
| `A^c` | complement of event A in sample space Omega | 1 |
| `n` | number of independent Bernoulli trials | 1 |
| `k` | number of observed successes (0 <= k <= n) | 1 |
| `p` | single-trial success probability in [0, 1] | 1 |
| `A,B` | events with nonzero conditioning probabilities for the displayed Bayes formula | 1 |
| `P` | probability measure | 1 |
| `X` | success count random variable | 1 |
| `\binom{n}{k}` | number of k-element subsets of n trials | 1 |

## References and computational evidence

Research bibliography keys: `kolmogorov1956prob`, `blitzstein2019prob`, `illowsky2023stats`, `mitocw1805`, `bayes1763essay`, `tversky1983conjunction`, `ieee754_2019`, `susanto2021matx`. Inspect [references.bib](references.bib) and the [source registry](../../SOURCE_REGISTRY.json) for locators, research-reported rights, and separate engineering check status. Candidate references are not verified merely by inclusion.

[Derivations](derivation.md) · [Indonesian learning notes](learn.id.md) · [Executable Python](examples.py) · [Test cases](test_cases.json) · [Evidence](evidence.md).
