"""Spectral analysis of an ordered operational-regime sequence.

This module analyzes the finite-state transition operator induced by regime
labels. It does not infer physical attractors or solve general nonlinear
diagonalization problems.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

import numpy as np


@dataclass
class DiagonalizationReport:
    n_regimes: int
    n_observations: int
    transition_counts: list[list[int]]
    row_counts: list[int]
    transition_matrix: list[list[float]]
    unobserved_rows: list[int]
    eigenvalues: list[dict[str, float]]
    eigenvectors_real: list[list[float]]
    eigenvectors_imag: list[list[float]]
    eigenvector_condition_number: float | None
    reconstruction_error: float | None
    diagonalizable_numerically: bool
    tolerance: float
    notes: list[str]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def build_transition_matrix(labels, n_regimes=None, smoothing=0.0):
    """Return row-stochastic transition matrix and integer transition counts."""
    x = np.asarray(labels)
    if x.ndim != 1 or x.size < 2:
        raise ValueError("labels must be a one-dimensional sequence of length >= 2")
    if not np.all(np.isfinite(x)) or not np.all(x == np.floor(x)):
        raise ValueError("labels must contain finite integers")
    x = x.astype(int)
    if np.any(x < 0):
        raise ValueError("labels must be non-negative")
    k = int(x.max()) + 1 if n_regimes is None else int(n_regimes)
    if k < 1 or np.any(x >= k):
        raise ValueError("n_regimes must include every observed label")
    if not np.isfinite(smoothing) or smoothing < 0:
        raise ValueError("smoothing must be finite and non-negative")

    counts = np.zeros((k, k), dtype=int)
    np.add.at(counts, (x[:-1], x[1:]), 1)
    weighted = counts.astype(float) + float(smoothing)
    row_totals = weighted.sum(axis=1)
    matrix = np.zeros((k, k), dtype=float)
    observed = row_totals > 0
    matrix[observed] = weighted[observed] / row_totals[observed, None]
    return matrix, counts


def analyze_regime_sequence(labels, n_regimes=None, smoothing=0.0, tolerance=1e-10):
    """Estimate and spectrally analyze the empirical regime-transition matrix."""
    if not np.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("tolerance must be finite and positive")
    matrix, counts = build_transition_matrix(labels, n_regimes, smoothing)
    row_counts = counts.sum(axis=1)
    unobserved = np.flatnonzero(row_counts == 0).tolist()
    notes = []
    if unobserved:
        notes.append(
            "Some declared regimes have no observed outgoing transitions; "
            "their rows are zero unless positive smoothing was applied."
        )
    if smoothing > 0:
        notes.append("Additive smoothing changes the estimated transition operator.")

    values, vectors = np.linalg.eig(matrix)
    condition = float(np.linalg.cond(vectors))
    invertible = np.isfinite(condition) and condition < 1.0 / tolerance
    reconstruction_error = None
    if invertible:
        reconstructed = vectors @ np.diag(values) @ np.linalg.inv(vectors)
        denom = max(float(np.linalg.norm(matrix, ord="fro")), np.finfo(float).eps)
        reconstruction_error = float(
            np.linalg.norm(matrix - reconstructed, ord="fro") / denom
        )
    else:
        notes.append(
            "Eigenvector matrix is singular or ill-conditioned at the requested "
            "tolerance; no diagonal reconstruction is reported."
        )

    if np.any(np.abs(values) > 1.0 + 100 * tolerance):
        notes.append(
            "An eigenvalue lies outside the unit disk beyond tolerance; inspect "
            "zero rows, smoothing, and numerical conditioning."
        )
    if not np.allclose(matrix.sum(axis=1)[row_counts > 0], 1.0, atol=100*tolerance):
        notes.append("At least one observed row failed the stochastic row-sum check.")

    eigenvalues = [{"real": float(v.real), "imag": float(v.imag)} for v in values]
    return DiagonalizationReport(
        n_regimes=matrix.shape[0],
        n_observations=int(np.asarray(labels).size),
        transition_counts=counts.tolist(),
        row_counts=row_counts.astype(int).tolist(),
        transition_matrix=matrix.tolist(),
        unobserved_rows=unobserved,
        eigenvalues=eigenvalues,
        eigenvectors_real=vectors.real.tolist(),
        eigenvectors_imag=vectors.imag.tolist(),
        eigenvector_condition_number=condition if np.isfinite(condition) else None,
        reconstruction_error=reconstruction_error,
        diagonalizable_numerically=bool(
            invertible and reconstruction_error is not None
            and reconstruction_error <= 100 * tolerance
        ),
        tolerance=float(tolerance),
        notes=notes,
    )
