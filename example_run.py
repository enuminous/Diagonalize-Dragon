import json

from diagonalize_dragon import analyze_regime_sequence

# Deliberately small, deterministic demonstration sequence.
# It is a software example, not empirical evidence for a physical system.
labels = (
    [0] * 8 + [1] * 5 + [2] * 4
    + [0] * 6 + [1] * 4 + [2] * 5
    + [0] * 7 + [1] * 3 + [2] * 6
)

report = analyze_regime_sequence(labels, n_regimes=3, smoothing=0.0)
print(json.dumps(report.to_dict(), indent=2))
