# Hypotheses and Predictions

## Rigor note

In this work, `wrong game` should be read as a concept relative to the initial state, the set of available policies, and the real exit menu. Whenever the text uses the expression in short form, that relativization remains implicitly active.

## H1

Systems that reinforce the winning game tend to persist in bad regimes even when their structural value falls.

Falsifier: find a regime in which winning the game consistently increases total structural value within the same real menu of alternatives.

## H2

The better local optimization becomes, the faster capture by the wrong game occurs, provided permanence is reinforced by observed reward.

Falsifier: observe continuous local improvement under retrospective reinforcement without any increase in expected lock-in.

## H3

If marginal local gain is smaller than the discounted premium of optionality, the myopic policy will be dominated by a structurally prudent policy.

Falsifier: find, in the bounded model with explicit exit cost, a parameter choice with `Gamma > 0` and `Delta r + eta chi (1-delta) < lambda (1-delta) Gamma`, yet still obtain higher structural value for the myopic policy.

## H4

The probability of staying in a bad game grows with observed local reward, provided exit has nonzero cost and the agent uses retrospective reinforcement.

Falsifier: systems with reward-based reinforcement in which permanence does not respond monotonically to reward.

## H5

When optionality is kept bounded and normalized, the concept of wrong game remains valid; it does not depend on growth or collapse to infinity.

Falsifier: remove unbounded state growth and watch the thesis disappear entirely.

## Empirical and computational predictions

- agents that are highly effective under local metrics may still have worse total trajectories;
- bad games tend to look good early and become too costly to leave later;
- the divergence between `r_t` and `J^pi` appears early in simulations even under bounded optionality;
- increasing `lambda`, the weight of the future, shifts the boundary between acceptable game and wrong game;
- bounding optionality in `[0,1]` preserves the central mechanism and removes an important mathematical artifact.

## Editorial prediction

Real cases of intelligent failure will appear in politics, business, career, and technology with the same causal structure, provided there is local reinforcement, a restricted exit menu, and erosion of future space.
