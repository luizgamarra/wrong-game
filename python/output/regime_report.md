# Regime Report

- total points: 304
- regime `wrong-game`: 141
- regime `local-gain-dominates`: 163
- regime `no-structural-premium`: 0

## Formal meaning of the axes

- `x` axis (`exploit_factor` or `kE`): measures how much optionality survives when the locally optimal policy `exploit` is repeated. The smaller `kE`, the more aggressive the structural erosion; the larger `kE`, the less optionality is lost per round.
- `y` axis (`optionality_weight` or `w`): measures the weight of optionality in the structural functional. The larger `w`, the stronger the penalty imposed on trajectories that compress future space.

## Quick reading

The main boundary appears when the structural weight of optionality becomes large enough to compensate for the local gain of `exploit`.
In the current model, class change is governed by the sign of the margin from Theorem 1 with explicit exit cost:

`margin = lambda (1-delta) Gamma - [Delta r + eta chi (1-delta)]`

- `margin > 0`  -> `wrong-game`
- `margin < 0`  -> `local-gain-dominates`

## Class change by structural weight

- for `w=0.50`, no grid point entered the `wrong-game` regime
- for `w=0.75`, no grid point entered the `wrong-game` regime
- for `w=1.00`, no grid point entered the `wrong-game` regime
- for `w=1.25`, no grid point entered the `wrong-game` regime
- for `w=1.50`, no grid point entered the `wrong-game` regime
- for `w=1.75`, no grid point entered the `wrong-game` regime

## Class change by optionality erosion

- for `kE=0.20`, the first weight that makes the game wrong is `w=2.75`
- for `kE=0.25`, the first weight that makes the game wrong is `w=2.75`
- for `kE=0.30`, the first weight that makes the game wrong is `w=2.75`
- for `kE=0.35`, the first weight that makes the game wrong is `w=2.75`
- for `kE=0.40`, the first weight that makes the game wrong is `w=2.75`
- for `kE=0.45`, the first weight that makes the game wrong is `w=2.75`

## Connection to the theory

- the map directly implements Proposition 6.1 of Work 01;
- the visual boundary in the SVG is the discrete version of the condition `Delta r + eta chi (1-delta) < lambda (1-delta) Gamma`;
- the absence of points in `no-structural-premium` indicates that, on the current grid, `Gamma > 0` for all simulated cases;
- the map does not prove universality of the concept, but it shows that the class `wrong-game` occupies a robust region rather than an isolated point;
- because `chi` is fixed on the grid, the diagram should be read as a two-dimensional slice of a larger parametric space.

## Examples

- `w=2.75`, `kE=0.2` -> `wrong-game`
- `w=2.75`, `kE=0.25` -> `wrong-game`
- `w=2.75`, `kE=0.3` -> `wrong-game`
- `w=0.5`, `kE=0.2` -> `local-gain-dominates`
- `w=0.5`, `kE=0.25` -> `local-gain-dominates`
- `w=0.5`, `kE=0.3` -> `local-gain-dominates`
