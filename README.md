# Diagonalize the Dragon

**A spectral analysis layer for distributed recursive attractor and regime-transition systems.**

This repository develops a separately versioned analysis technique that takes ordered state observations and operational regime assignments from [DRAGON](https://github.com/enuminous/Dragon), then studies the regime-transition operator through spectral decomposition.

It does **not** replace or silently modify DRAGON v1. It is an experimental companion package.

## Why this exists

DRAGON identifies operational regimes, measures persistence and escape-related trajectory features, and evaluates prediction of future regime transitions. Diagonalize the Dragon asks a second question:

> Once a system's regimes and transitions have been identified, what dynamical structure is visible when the transition operator is expressed in its eigenmodes—and what structure remains outside that modal description?

The technique is organized around four operations:

1. **Construct** a row-stochastic transition operator from an ordered regime sequence.
2. **Diagonalize** the operator where possible, retaining complex eigenvalues and reporting eigenvector conditioning.
3. **Reconstruct** the operator from its modal representation and measure numerical residual.
4. **Expose** limitations: reducibility, repeated eigenvalues, defective or ill-conditioned matrices, finite-sample uncertainty, and mismatch between operational clusters and physical attractors.

## Mathematical core

For (K) operational regimes, let (N_{ij}) count observed transitions from regime (i) to regime (j). With optional additive smoothing α ≥ 0,

[
P_{ij} = \frac{N_{ij}+\alpha}{\sum_j(N_{ij}+\alpha)}.
]

If (P) is diagonalizable,

[
P = V\Lambda V^{-1}.
]

The implementation reports eigenvalues, eigenvectors, condition number of (V), and the reconstruction residual

[
\varepsilon_{\mathrm{recon}} =
\frac{\|P - V\Lambda V^{-1}\|_F}{\max(\|P\|_F,\epsilon)}.
]

The eigenvalues describe modes of the *estimated finite-state transition operator*. They are not automatically physical frequencies, conserved quantities, or proof of an underlying attractor. If (V) is singular or numerically ill-conditioned, the package reports that limitation rather than presenting an unstable diagonalization as a result.

## Quick start

Requires Python 3.10+ and NumPy.

```bash
python -m pip install -r requirements.txt
python example_run.py
pytest -q
```

```python
from diagonalize_dragon import analyze_regime_sequence

report = analyze_regime_sequence(
    labels=[0, 0, 1, 1, 2, 2, 0, 1, 2, 0],
    n_regimes=3,
    smoothing=0.0,
)
print(report.to_dict())
```

## Repository map

- `diagonalize_dragon.py` — transition operator and spectral analysis.
- `SPECIFICATION.md` — definitions, assumptions, and acceptance criteria.
- `tests/` — deterministic unit tests.
- `example_run.py` — reproducible synthetic demonstration.
- `STATUS.md` — evidence ledger and unresolved obligations.

## Relationship to DRAGON

Upstream DRAGON remains the source of operational regime assignments and trajectory features. Its README explicitly cautions that KMeans clusters are not automatically physical attractors. This package preserves that boundary.

Upstream source: [enuminous/Dragon](https://github.com/enuminous/Dragon). The new package does not claim that spectral analysis validates DRAGON's scientific hypothesis or establishes physical phase transitions.

## What “diagonalize” means here

The current executable definition is spectral decomposition of the empirical regime-transition matrix. It is deliberately narrower than a general claim about diagonalizing every nonlinear system. For non-normal, defective, time-varying, or nonlinear dynamics, a single eigenbasis may be inadequate. Those cases are recorded as limitations and future research targets, not silently treated as solved.

The Cantor dedication in the related creative work is retained as context, but no Cantor diagonal argument is used as a mathematical proof in this implementation.

## Status

<em>Experimental research software.</em> The finite-state spectral routine and its unit tests are software artifacts. No physical system, real-world attractor, or general nonlinear diagonalization theorem is validated by this repository.
