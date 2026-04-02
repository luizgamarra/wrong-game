from __future__ import annotations

import pathlib
import sys

import pytest


ROOT = pathlib.Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(ROOT))

from jogo_errado_model import (  # noqa: E402
    BoundedOptionalityParams,
    CaptureParams,
    CompetenceTrapParams,
    effective_local_gap,
    expected_bad_game_duration,
    exploit_optionality_at,
    finite_horizon_value,
    infinite_horizon_value_exploit,
    infinite_horizon_value_preserve,
    lambda_star,
    preserve_optionality_at,
    stay_probability,
    stay_probability_derivative,
    structural_optionality_premium,
    structural_value_gap,
    theorem_1_condition_holds,
    theorem_1_margin,
)


def test_theorem_1_condition_identifies_wrong_game_region() -> None:
    params = BoundedOptionalityParams()

    assert params.exploit_reward > params.preserve_reward
    assert structural_optionality_premium(params) > 0.0
    assert theorem_1_condition_holds(params)
    assert theorem_1_margin(params) > 0.0
    assert structural_value_gap(params) > 0.0
    assert infinite_horizon_value_preserve(params) > infinite_horizon_value_exploit(params)


def test_when_condition_fails_exploit_can_dominate() -> None:
    params = BoundedOptionalityParams(
        optionality_weight=0.10,
        exploit_reward=5.0,
        preserve_reward=3.0,
        exploit_factor=0.8,
        preserve_gap_factor=0.9,
        exit_cost=0.0,
    )

    assert not theorem_1_condition_holds(params)
    assert infinite_horizon_value_exploit(params) > infinite_horizon_value_preserve(params)


def test_exit_cost_raises_required_structural_weight() -> None:
    low_cost = BoundedOptionalityParams(exit_cost=0.0)
    high_cost = BoundedOptionalityParams(exit_cost=2.0)

    assert effective_local_gap(high_cost) > effective_local_gap(low_cost)
    assert lambda_star(high_cost) > lambda_star(low_cost)


def test_value_gap_is_monotone_in_optionality_weight_when_premium_positive() -> None:
    low_weight = BoundedOptionalityParams(optionality_weight=2.8)
    high_weight = BoundedOptionalityParams(optionality_weight=4.0)

    assert structural_optionality_premium(low_weight) > 0.0
    assert structural_value_gap(high_weight) > structural_value_gap(low_weight)


def test_optionality_remains_bounded_in_both_policies() -> None:
    params = BoundedOptionalityParams()

    for step in range(40):
        exploit = exploit_optionality_at(step, params)
        preserve = preserve_optionality_at(step, params)
        assert 0.0 <= exploit <= 1.0
        assert 0.0 <= preserve <= 1.0


def test_finite_horizon_simulation_matches_structural_preference() -> None:
    params = BoundedOptionalityParams()

    exploit_value = finite_horizon_value(params, "exploit", horizon=40)
    preserve_value = finite_horizon_value(params, "preserve", horizon=40)

    assert exploit_value < preserve_value


def test_stay_probability_grows_with_reward() -> None:
    params = CaptureParams()

    low = stay_probability(1.0, params)
    high = stay_probability(5.0, params)

    assert high > low
    assert stay_probability_derivative(3.0, params) > 0.0


def test_expected_bad_game_duration_grows_with_competence() -> None:
    params = CompetenceTrapParams()

    low_competence = expected_bad_game_duration(0.2, params)
    high_competence = expected_bad_game_duration(0.8, params)

    assert high_competence > low_competence


def test_lambda_star_is_positive_in_wrong_game_region() -> None:
    params = BoundedOptionalityParams()

    assert lambda_star(params) > 0.0


def test_invalid_discount_factor_raises() -> None:
    with pytest.raises(ValueError):
        BoundedOptionalityParams(delta=1.2)


def test_invalid_exit_cost_raises() -> None:
    with pytest.raises(ValueError):
        BoundedOptionalityParams(exit_cost=-0.1)
