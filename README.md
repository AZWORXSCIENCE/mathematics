![AZWORX SCIENCE — mathematics repository header](https://raw.githubusercontent.com/AZWORXSCIENCE/.github/8484d5889581d0a60b0e62708364656e65051f30/branding/repositories/mathematics/header.svg)

# AZWORX Science — mathematics

Perpustakaan matematika · Mathematical theory, proofs and executable examples.

**Open Knowledge. Verifiable Science. Intelligent Research.**

Mission 05 — Mathematics MVP. This repository contains six bilingual engineering drafts. The founder authorized the mathematics implementation and pull request on 2026-12-16; publication, release, license grants and merge require separate approval. All concepts remain **L0 / NOASSERTION**.

## Learn and explore

| Concept | Canonical theory | Belajar (Indonesia) | Proof and computation |
| --- | --- | --- | --- |
| Linear equations | [Theory](concepts/linear-equations/theory.md) | [Catatan](concepts/linear-equations/learn.id.md) | [Derivations](concepts/linear-equations/derivation.md) · [Evidence](concepts/linear-equations/evidence.md) |
| Linear functions | [Theory](concepts/linear-functions/theory.md) | [Catatan](concepts/linear-functions/learn.id.md) | [Derivations](concepts/linear-functions/derivation.md) · [Evidence](concepts/linear-functions/evidence.md) |
| Two-dimensional vectors | [Theory](concepts/vectors-2d/theory.md) | [Catatan](concepts/vectors-2d/learn.id.md) | [Derivations](concepts/vectors-2d/derivation.md) · [Evidence](concepts/vectors-2d/evidence.md) |
| Trigonometry | [Theory](concepts/right-triangles/theory.md) | [Catatan](concepts/right-triangles/learn.id.md) | [Derivations](concepts/right-triangles/derivation.md) · [Evidence](concepts/right-triangles/evidence.md) |
| Introduction to derivatives | [Theory](concepts/derivative-intro/theory.md) | [Catatan](concepts/derivative-intro/learn.id.md) | [Derivations](concepts/derivative-intro/derivation.md) · [Evidence](concepts/derivative-intro/evidence.md) |
| Discrete probability | [Theory](concepts/discrete-intro/theory.md) | [Catatan](concepts/discrete-intro/learn.id.md) | [Derivations](concepts/discrete-intro/derivation.md) · [Evidence](concepts/discrete-intro/evidence.md) |

Each package includes a Core Schema record, theory, Indonesian notes, derivations, executable examples, declarative test cases, references and evidence. The [dependency catalog](CONCEPT_DEPENDENCIES.json) preserves the six canonical IDs without any physics dependency.

## Reproduce the checks

Python 3.12 recommended. The computational examples and repository tests use the Python standard library.

```sh
python -m unittest discover -s tests -v
```

For structural validation, use the exact [reviewed Core commit](https://github.com/AZWORXSCIENCE/core/tree/46b19bfead19ddebf3462302915ae448273e2425), checked out alongside this repository:

```sh
git clone https://github.com/AZWORXSCIENCE/core.git ../azworx-core
git -C ../azworx-core checkout --detach 46b19bfead19ddebf3462302915ae448273e2425
python -m venv .venv
.venv/bin/python -m pip install -r ../azworx-core/requirements.txt
.venv/bin/python ../azworx-core/validator.py concepts/*/concept.json
.venv/bin/python -m unittest discover -s tests -v
```

On Windows, use the environment's `.venv\Scripts\python.exe` and list the six concept paths if the shell does not expand globs. CI performs the same checks on a read-only runner.

## Evidence, governance and rights

- [Mission 05 engineering report](evidence/mission-05.md) and [actual local results](evidence/results.json).
- [Source registry](SOURCE_REGISTRY.json), [master bibliography](REFERENCES.bib), [licensing/provenance](LICENSE_AND_PROVENANCE.md), [AI disclosure](AI_DISCLOSURE.md).
- [Roadmap](ROADMAP.md) · [Contributing](CONTRIBUTING.md) · [AGENTS](AGENTS.md) · [Canonical science standard](https://github.com/AZWORXSCIENCE/science/blob/main/standards/SCIENTIFIC_STANDARD.md).

A green test or schema result is not scientific certification. No blanket license grant, scientific release, L3 reproduction or L4 expert review is asserted. Existing branding remains under its existing rights.
