# Diagonalize the Dragon — Technical Specification

**Version:** 0.1.0  
**Status:** Proposed operational technique; implementation in this repository is experimental.

## 1. Scope

The method receives an ordered sequence of operational regime labels, typically produced by DRAGON. It estimates a finite-state transition operator and studies its spectral representation.

It is not a replacement for the DRAGON regime detector, a proof that clusters are physical attractors, or a general diagonalization procedure for nonlinear dynamics.

## 2. Inputs

- Ordered integer regime labels r_t in {0,...,K-1}.
- Declared regime count K.
- Additive smoothing parameter alpha >= 0.
- Optional requirement that every declared regime be observed.

Labels must be finite, integer-valued, and within the declared range. Temporal order is meaningful and must not be shuffled.

## 3. Transition operator

Define N_ij as the number of adjacent observations with r_t=i and r_(t+1)=j.

With smoothing alpha,

P_ij = (N_ij + alpha) / sum_j(N_ij + alpha).

Rows with no outgoing observations are handled explicitly: without smoothing they remain zero rows and are marked unobserved; with positive smoothing they become uniform rows. The implementation records row counts so that smoothing cannot disguise missing evidence.

## 4. Spectral decomposition

For a square transition matrix P, compute

P V = V Lambda.

When the eigenvector matrix V is invertible and sufficiently conditioned,

P_reconstructed = V Lambda V^{-1}.

Report:
- eigenvalues (real and imaginary parts);
- eigenvectors;
- eigenvector condition number;
- normalized Frobenius reconstruction residual;
- row transition counts and transition matrix;
- whether the matrix is diagonalizable under the numerical tolerance.

Eigenvalue ordering is not semantically meaningful; output ordering is a deterministic presentation choice only. Complex eigenpairs are retained.

## 5. Interpretation

For a row-stochastic matrix with fully observed rows, eigenvalues lie in or numerically near the unit disk. The eigenvalue at or near 1 reflects stationary structure under the estimated transition operator. Other eigenvalues describe decay, persistence, or oscillatory components in this finite-state representation.

These interpretations require care:
- reducible chains can have multiple unit eigenvalues;
- repeated eigenvalues may have incomplete eigenspaces;
- non-normal matrices can have transient amplification not summarized by eigenvalue magnitudes alone;
- finite samples can make the estimated operator unstable;
- operational regime labels depend on upstream feature choices and clustering;
- a transition matrix is not a full nonlinear state-space model.

## 6. Residual and extension boundary

The first implementation's residual is the numerical reconstruction error of the spectral factorization. It is **not** the residual operator proposed in earlier exploratory discussion, and it does not establish an omitted physical mode.

Future extensions may compare:
- full transition operator vs truncated modal reconstruction;
- spectral modes vs raw-state and DRAGON predictors;
- stationary vs rolling-window transition operators;
- eigenvalue analysis vs singular-value and Schur decompositions;
- sensitivity to clustering, label permutations, smoothing, and sample size.

Each extension requires its own specification, frozen evaluation, and tests.

## 7. Acceptance criteria

- Transition counts exactly match the ordered label sequence.
- Stochastic rows sum to one when observed or smoothed.
- Unobserved rows are identified.
- Diagonalizable matrices reconstruct within declared numerical tolerance.
- Ill-conditioned or defective cases are reported, not hidden.
- Tests include identity, cyclic, reducible, and unobserved-state examples.
- Results are reproducible for fixed inputs and library versions.

## 8. Non-claims

This specification does not claim:
- that a cluster is a physical attractor;
- that a finite-state transition matrix captures all system dynamics;
- that every transition matrix is diagonalizable;
- that eigenvalues are physical frequencies;
- that a residual proves emergent or hidden structure;
- that Cantor's theorem supplies a dynamical-systems result;
- that synthetic examples constitute empirical validation.
