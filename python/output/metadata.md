# Simulation Metadata

- generated_at_utc: `2026-04-02T03:42:24+00:00`
- model_version: `wrong-game-core-exit-cost-v1`
- total_points: `304`
- wrong_game_points: `141`
- local_gain_points: `163`

## Grid range

- `optionality_weight`: `0.50` to `5.00`, step `0.25`
- `exploit_factor`: `0.20` to `0.95`, step `0.05`

## Fixed parameters

- `delta`: `0.9`
- `initial_optionality`: `0.6`
- `exploit_reward`: `5.0`
- `preserve_reward`: `3.0`
- `preserve_gap_factor`: `0.7`
- `exit_cost`: `0.75`
- `exit_cost_weight`: `1.0`

## Classification rule

- `premium = Sum_P - Sum_E`
- `effective_gap = Delta r + eta chi (1-delta)`
- `margin = lambda (1-delta) premium - effective_gap`
- `wrong-game` when `premium > 0` and `margin > 0`
