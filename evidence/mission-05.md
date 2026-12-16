# Mission 05 Mathematics — local engineering evidence

Authorized scope: [issue #5](https://github.com/AZWORXSCIENCE/mathematics/issues/5), 2026-12-16. Founder authorized all six mathematics concepts in one PR. Base revision `81fadc2e3a1cb7141eb3543128aa19f07b84efc7`. No changes to physics, governance or reserved repositories.

## Actual execution

| Concept | Research cases | Added regressions | Passed |
| --- | ---: | ---: | ---: |
| `math.algebra.linear-equations` | 9 | 6 | 15/15 |
| `math.calculus.derivative-intro` | 6 | 3 | 9/9 |
| `math.functions.linear-functions` | 6 | 4 | 10/10 |
| `math.geometry.vectors-2d` | 7 | 4 | 11/11 |
| `math.probability.discrete-intro` | 6 | 4 | 10/10 |
| `math.trigonometry.right-triangles` | 5 | 3 | 8/8 |
| Total | 39 | 24 | 63/63 |

Five package-integrity checks also passed, giving **68/68** unittest cases. Six Core validations passed (structure only). Python 3.12.16, local preinstalled jsonschema 4.26.0; dependency versions are listed in [results.json](results.json). No claim of a fresh environment install locally. CI is configured to install the exact reviewed Core requirements and validate the commit. CI result and exact PR revision must be read from GitHub; the pre-commit record does not predict its outcome.

The test manifest preserves the original 39 mathematics cases. JSON special numeric values are translated into float NaN/Infinity only for explicit invalid-input fixtures; no arbitrary expression evaluation. Added regressions check small nonzero coefficients, zero-rank contradiction, scale sensitivity, representability limits, near-parallel angles, near-degenerate triangles, rounded derivative sample spacing, and probability bounds. Results are compared to the research expectations or independently established analytical boundary values, with unchanged original comparison tolerances. Tiny-value cases use zero absolute tolerance as marked.

## Changes and limitations

- Converted all 6 mathematics packages from the founder-supplied research PDF. Recovered 24 bibliography keys and metadata; source landing pages, catalog records, or selected section/excerpts were inspected. The source registry distinguishes scope of the check from the Gemini report. It does not certify every claim or assert reuse authority.
- The previous PDF intake found three failed linear solver regression checks: tiny nonzero scalar, contradictory zero coefficient matrix, and scaled nonsingular identity. Replaced tolerance-based rank decisions with exact rational rank on finite binary64 inputs; all three now pass. Approximate measured inputs can remain ill-conditioned.
- Corrected affine versus strict linearity, stable vector angles and triangle cosine-law cancellation, finite-difference assumptions and distinct samples, exact probability bounds and Bayes underflow.
- Original theory and Indonesian learning notes were retained with targeted corrections. Formatted derivations and equations; the source report is not redistributed. Python standard library only for computations; Core contract pinned to the audited revision.
- Six canonical IDs, translations 0.1.0, internally resolved acyclic dependencies. No physics dependency. No external paid services, package release, or license grant.
- All records remain L0 / NOASSERTION. Local test results are not independent scientific certification; full claim matching, human provenance/rights review and independent human/expert reproduction remain open.

Detailed [actual results](results.json) include per-case inputs, outputs, tolerances, core output and code/test digests. The source PDF fingerprint and rights boundaries are in [LICENSE_AND_PROVENANCE.md](../LICENSE_AND_PROVENANCE.md).
