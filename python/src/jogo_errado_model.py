from __future__ import annotations

from dataclasses import dataclass, field
import math


@dataclass(frozen=True)
class BoundedOptionalityParams:
    delta: float = 0.90
    optionality_weight: float = 3.25
    initial_optionality: float = 0.6
    exploit_reward: float = 5.0
    preserve_reward: float = 3.0
    exploit_factor: float = 0.60
    preserve_gap_factor: float = 0.70
    exit_cost: float = 0.75
    exit_cost_weight: float = 1.0

    def __post_init__(self) -> None:
        if not (0.0 < self.delta < 1.0):
            raise ValueError("delta must be in (0, 1)")
        if not (0.0 <= self.initial_optionality <= 1.0):
            raise ValueError("initial_optionality must be in [0, 1]")
        if not (0.0 <= self.exploit_factor < 1.0):
            raise ValueError("exploit_factor must be in [0, 1)")
        if not (0.0 <= self.preserve_gap_factor < 1.0):
            raise ValueError("preserve_gap_factor must be in [0, 1)")
        if self.optionality_weight <= 0.0:
            raise ValueError("optionality_weight must be positive")
        if self.exit_cost < 0.0:
            raise ValueError("exit_cost must be non-negative")
        if self.exit_cost_weight < 0.0:
            raise ValueError("exit_cost_weight must be non-negative")


@dataclass(frozen=True)
class CaptureParams:
    bias: float = -1.0
    reward_sensitivity: float = 0.35
    exit_cost_sensitivity: float = 0.15
    exit_cost: float = 2.0

    def __post_init__(self) -> None:
        if self.reward_sensitivity <= 0.0:
            raise ValueError("reward_sensitivity must be positive")


@dataclass(frozen=True)
class CompetenceTrapParams:
    low_reward: float = 1.0
    high_reward: float = 5.0
    capture: CaptureParams = field(default_factory=CaptureParams)

    def __post_init__(self) -> None:
        if self.high_reward <= self.low_reward:
            raise ValueError("high_reward must be greater than low_reward")


def geometric_sum(delta: float) -> float:
    return 1.0 / (1.0 - delta)


def bounded_optionality_sum_exploit(params: BoundedOptionalityParams) -> float:
    return params.initial_optionality / (1.0 - params.delta * params.exploit_factor)


def bounded_optionality_sum_preserve(params: BoundedOptionalityParams) -> float:
    return geometric_sum(params.delta) - (
        (1.0 - params.initial_optionality)
        / (1.0 - params.delta * params.preserve_gap_factor)
    )


def structural_optionality_premium(params: BoundedOptionalityParams) -> float:
    return bounded_optionality_sum_preserve(params) - bounded_optionality_sum_exploit(
        params
    )


def theorem_1_threshold(params: BoundedOptionalityParams) -> float:
    return (
        params.optionality_weight
        * (1.0 - params.delta)
        * structural_optionality_premium(params)
    )


def effective_local_gap(params: BoundedOptionalityParams) -> float:
    return (
        params.exploit_reward
        - params.preserve_reward
        + params.exit_cost_weight * params.exit_cost * (1.0 - params.delta)
    )


def theorem_1_margin(params: BoundedOptionalityParams) -> float:
    return theorem_1_threshold(params) - effective_local_gap(params)


def theorem_1_condition_holds(params: BoundedOptionalityParams) -> bool:
    return (
        structural_optionality_premium(params) > 0.0
        and theorem_1_margin(params) > 0.0
    )


def lambda_star(params: BoundedOptionalityParams) -> float:
    premium = structural_optionality_premium(params)
    if premium <= 0.0:
        raise ValueError("lambda_star is undefined when structural premium is non-positive")
    return effective_local_gap(params) / ((1.0 - params.delta) * premium)


def infinite_horizon_value_exploit(params: BoundedOptionalityParams) -> float:
    reward_term = params.exploit_reward * geometric_sum(params.delta)
    optionality_term = params.optionality_weight * bounded_optionality_sum_exploit(params)
    return reward_term + optionality_term


def infinite_horizon_value_preserve(params: BoundedOptionalityParams) -> float:
    reward_term = params.preserve_reward * geometric_sum(params.delta)
    optionality_term = params.optionality_weight * bounded_optionality_sum_preserve(params)
    exit_term = params.exit_cost_weight * params.exit_cost
    return reward_term + optionality_term - exit_term


def structural_value_gap(params: BoundedOptionalityParams) -> float:
    return infinite_horizon_value_preserve(params) - infinite_horizon_value_exploit(params)


def exploit_optionality_at(step: int, params: BoundedOptionalityParams) -> float:
    return params.initial_optionality * (params.exploit_factor**step)


def preserve_optionality_at(step: int, params: BoundedOptionalityParams) -> float:
    return 1.0 - (1.0 - params.initial_optionality) * (
        params.preserve_gap_factor**step
    )


def logistic(z: float) -> float:
    return 1.0 / (1.0 + math.exp(-z))


def stay_probability(reward: float, params: CaptureParams) -> float:
    z = (
        params.bias
        + params.reward_sensitivity * reward
        + params.exit_cost_sensitivity * params.exit_cost
    )
    return logistic(z)


def stay_probability_derivative(reward: float, params: CaptureParams) -> float:
    probability = stay_probability(reward, params)
    return params.reward_sensitivity * probability * (1.0 - probability)


def expected_reward_given_competence(
    competence: float, params: CompetenceTrapParams
) -> float:
    return competence * params.high_reward + (1.0 - competence) * params.low_reward


def expected_bad_game_duration(
    competence: float, params: CompetenceTrapParams
) -> float:
    reward = expected_reward_given_competence(competence, params)
    probability = stay_probability(reward, params.capture)
    return 1.0 / (1.0 - probability)


def finite_horizon_value(
    params: BoundedOptionalityParams, policy: str, horizon: int
) -> float:
    total = 0.0

    for step in range(horizon):
        if policy == "exploit":
            reward = params.exploit_reward
            optionality = exploit_optionality_at(step, params)
            exit_cost = 0.0
        elif policy == "preserve":
            reward = params.preserve_reward
            optionality = preserve_optionality_at(step, params)
            exit_cost = params.exit_cost if step == 0 else 0.0
        else:
            raise ValueError(f"Unknown policy: {policy}")

        utility = (
            reward
            + params.optionality_weight * optionality
            - params.exit_cost_weight * exit_cost
        )
        total += (params.delta**step) * utility

    return total


def demo() -> str:
    params = BoundedOptionalityParams()
    competence_params = CompetenceTrapParams()

    lines = [
        "Bounded wrong-game model",
        f"Structural optionality premium: {structural_optionality_premium(params):.4f}",
        f"Effective local gap: {effective_local_gap(params):.4f}",
        f"Theorem 1 condition holds: {theorem_1_condition_holds(params)}",
        f"lambda*: {lambda_star(params):.4f}",
        f"Infinite value exploit: {infinite_horizon_value_exploit(params):.4f}",
        f"Infinite value preserve: {infinite_horizon_value_preserve(params):.4f}",
        f"Expected duration with competence 0.2: {expected_bad_game_duration(0.2, competence_params):.4f}",
        f"Expected duration with competence 0.8: {expected_bad_game_duration(0.8, competence_params):.4f}",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    print(demo())
