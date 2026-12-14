import numpy as np
import pytest

from diagonalize_dragon import analyze_regime_sequence, build_transition_matrix


def test_transition_counts_preserve_order():
    matrix, counts = build_transition_matrix([0, 0, 1, 2, 1, 0], n_regimes=3)
    assert counts.tolist() == [[1, 1, 0], [1, 0, 1], [0, 1, 0]]
    assert np.allclose(matrix.sum(axis=1), 1.0)


def test_cycle_has_unit_modulus_modes():
    report = analyze_regime_sequence([0, 1, 2, 0, 1, 2], n_regimes=3)
    moduli = sorted(round(abs(complex(v["real"], v["imag"])), 8)
                    for v in report.eigenvalues)
    assert moduli == [1.0, 1.0, 1.0]
    assert report.diagonalizable_numerically
    assert report.reconstruction_error < 1e-8


def test_unobserved_row_is_explicit():
    report = analyze_regime_sequence([0, 1, 0, 1], n_regimes=3)
    assert report.unobserved_rows == [2]
    assert report.transition_matrix[2] == [0.0, 0.0, 0.0]
    assert report.row_counts == [2, 1, 0]


def test_smoothing_fills_unobserved_row_but_records_it():
    report = analyze_regime_sequence([0, 1, 0, 1], n_regimes=3, smoothing=1.0)
    assert report.unobserved_rows == [2]
    assert report.transition_matrix[2] == pytest.approx([1/3, 1/3, 1/3])
    assert any("smoothing" in note.lower() for note in report.notes)


def test_invalid_labels_rejected():
    with pytest.raises(ValueError):
        build_transition_matrix([0, -1, 1])
    with pytest.raises(ValueError):
        build_transition_matrix([0, 1, 3], n_regimes=3)
    with pytest.raises(ValueError):
        build_transition_matrix([0.0, 1.5, 0.0])


def test_reducible_operator_is_diagonalizable_when_eigenbasis_is_complete():
    report = analyze_regime_sequence([0, 0, 1, 0], n_regimes=2)
    assert np.allclose(report.transition_matrix, [[0.5, 0.5], [1.0, 0.0]])
    assert report.diagonalizable_numerically
    assert report.reconstruction_error < 1e-8
