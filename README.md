# Sharp public-flag bounds for the Stasiuk–Lütkenhaus–Tan erasure conjecture

**Authors:** Haobo Ma, Wenlin Zhang

For the unnumbered operational conjecture after Theorem 2, Section III A, p. 5 of Stasiuk–Lütkenhaus–Tan (arXiv:2212.06975v3), we give sharp public-flag erasure bounds and an elementary proof of the unflagged nondisturbance consequence of Koashi–Imoto (2002). A Bell-violating three-qubit witness prevents every joint channel from equating the error states while fixing both correct states. For a real qubit family, the minimum residual error-state trace distance under exact preservation is sqrt(1-s^2) abs(cos(2 theta)); an explicit random-unitary channel attains it. At the rational witness this minimum is 399760004/500100005, whereas allowing disturbance gives the tradeoff lower bound 38004/50005 for total disturbance plus residual distance. We also construct a Chernoff-preserving measurement for this family and state the orthogonal-record sufficient condition with its earlier QKD antecedents. These are statements about operations on a fixed realization, not replacement attacks with the same observed correlations.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24410097](https://doi.org/10.5281/zenodo.24410097)
- Concept DOI: [https://doi.org/10.5281/zenodo.24410096](https://doi.org/10.5281/zenodo.24410096)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [stasiuk-lutkenhaus-tan-error-state-erasure](https://mathesis-omega-research.apps.chrono-ai.fun/papers/stasiuk-lutkenhaus-tan-error-state-erasure?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Sharp public-flag bounds for the Stasiuk–Lütkenhaus–Tan erasure conjecture. Mathesis, version 3. https://doi.org/10.5281/zenodo.24410097

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Proposition (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/abb48f723fe221da235c625800ba0d2ca1755296/D5/S3/Quantum/Foundation/StasiukLutkenhausTanErrorStateErasureRefutation.lean) | No public receipt |
| Theorem (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/abb48f723fe221da235c625800ba0d2ca1755296/D5/S3/Quantum/Foundation/StasiukLutkenhausTanErrorStateErasureRefutation.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/abb48f723fe221da235c625800ba0d2ca1755296/D5/S3/Quantum/Foundation/StasiukLutkenhausTanErrorStateErasureRefutation.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/abb48f723fe221da235c625800ba0d2ca1755296/D5/S3/Quantum/Foundation/StasiukLutkenhausTanErrorStateErasureRefutation.lean) | No public receipt |
| Theorem (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/abb48f723fe221da235c625800ba0d2ca1755296/D5/S3/Quantum/Foundation/StasiukLutkenhausTanErrorStateErasureRefutation.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/abb48f723fe221da235c625800ba0d2ca1755296/D5/S3/Quantum/Foundation/StasiukLutkenhausTanErrorStateErasureRefutation.lean) | No public receipt |
| Proposition (s7) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/abb48f723fe221da235c625800ba0d2ca1755296/D5/S3/Quantum/Foundation/StasiukLutkenhausTanErrorStateErasureRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
