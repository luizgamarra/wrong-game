# MATLAB Agenda

## Variables

- `x_t`: aggregate state
- `g_t`: game index
- `r_t`: local payoff
- `J^pi`: structural value
- `o_t`: optionality
- `l_t`: lock-in
- `chi`: explicit exit cost

## Minimum experiments

1. Simulate two policies, `exploit` and `preserve`, inside the bounded-optionality model.
2. Add retrospective reinforcement so that local victory raises the probability of staying in the same game.
3. Measure when the agent wins locally while losing structurally.

## Expected plots

- `r_t` rising while structural value deteriorates;
- trajectories of `o_t` under `exploit` and `preserve`;
- sensitivity of the wrong-game boundary to `w`, `kE`, and `chi`.

## Recommended analytical extension

1. Implement the bounded structural-erosion model with two actions: `exploit` and `preserve`.
2. Numerically verify the sufficient condition:
   `Delta r + eta chi (1-delta) < lambda (1-delta) Gamma`.
3. Introduce a logistic stay function to model capture by victory.
4. Compare agents with different levels of local competence `q`.

## Metrics to record

- discounted structural value `J^pi`;
- average optionality over time;
- expected time until exit from the bad game;
- difference between accumulated immediate reward and accumulated structural utility.

## Canonical note

This agenda is aligned with the current canonical model: infinite horizon, bounded optionality, and explicit exit cost. It should not be read as an older finite-horizon or zero-exit-cost formulation.
