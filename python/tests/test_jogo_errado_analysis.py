from __future__ import annotations

import pathlib
import sys


SRC = pathlib.Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC))

from jogo_errado_analysis import (  # noqa: E402
    classify_regime,
    generate_outputs,
    phase_slices_by_factor,
    phase_slices_by_weight,
    sweep_parameter_grid,
)
from jogo_errado_model import BoundedOptionalityParams  # noqa: E402


def test_sweep_parameter_grid_is_non_empty() -> None:
    rows = sweep_parameter_grid()
    assert rows
    assert any(row["regime"] == "wrong-game" for row in rows)
    assert any(row["regime"] == "local-gain-dominates" for row in rows)


def test_classify_regime_returns_known_label() -> None:
    label = classify_regime(BoundedOptionalityParams())
    assert label in {
        "wrong-game",
        "local-gain-dominates",
        "no-structural-premium",
    }


def test_generate_outputs_creates_files() -> None:
    outputs = generate_outputs()
    for path in outputs.values():
        assert path.exists()
        assert path.stat().st_size > 0


def test_first_wrong_weight_is_non_decreasing_in_exploit_factor() -> None:
    rows = sweep_parameter_grid()
    slices = phase_slices_by_factor(rows)
    thresholds = [
        float(row["first_weight_wrong"])
        for row in slices
        if row["first_weight_wrong"] != ""
    ]

    assert thresholds == sorted(thresholds)


def test_max_wrong_exploit_factor_is_non_decreasing_in_weight() -> None:
    rows = sweep_parameter_grid()
    slices = phase_slices_by_weight(rows)
    maxima = [
        float(row["max_kE_wrong"])
        for row in slices
        if row["max_kE_wrong"] != ""
    ]

    assert maxima == sorted(maxima)
