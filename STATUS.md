# Status and Evidence Ledger

## Current state

- [x] Separate repository created for the diagonalization extension.
- [x] Mathematical scope and input/output contract specified.
- [x] Reference implementation added.
- [x] Deterministic tests added.
- [ ] Local test suite executed in a clean environment.
- [ ] Independent implementation/review.
- [ ] Evaluation on a frozen DRAGON output dataset.
- [ ] Rolling-window and non-normal operator analysis.
- [ ] Lean formalization of selected finite-dimensional claims.

## Evidence categories

| Item | Status | Evidence boundary |
|---|---|---|
| Transition-count construction | Implemented | Finite sequence arithmetic |
| Row-stochastic normalization | Implemented | Depends on observed/smoothed row |
| Eigenvalue/eigenvector computation | Implemented | NumPy numerical routine |
| Diagonal reconstruction residual | Implemented | Numerical, tolerance-dependent |
| Unit tests | Added, not yet run here | Test presence is not a passing result |
| Physical attractor interpretation | Unvalidated | Requires recurrence, convergence, perturbation and replication evidence |
| General nonlinear diagonalization | Not established | Outside current scope |
| Cantor diagonal argument | Not implemented | Album dedication is contextual, not a proof step |

## Provenance

- Upstream project: [enuminous/Dragon](https://github.com/enuminous/Dragon)
- Upstream role: operational regime and attractor-candidate analysis.
- This repository: separate spectral analysis of the finite-state regime-transition operator.
- Related Zoo notes describe DRAGON as using state-space clustering, persistence, distance-to-regime, trajectory velocity/acceleration, directional change, escape pressure, recursive attractor strength, and future transition prediction.

## Version discipline

Do not alter upstream DRAGON v1 as part of this repository. Record any change in regime definitions, preprocessing, smoothing, matrix estimation, numerical tolerance, or evaluation split as a new version.
